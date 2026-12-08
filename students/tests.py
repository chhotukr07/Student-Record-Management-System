
from django.test import TestCase
from django.db import IntegrityError, transaction
from django.contrib.auth.models import User, Group, Permission
from django.urls import reverse

from .models import Student


class StudentModelTest(TestCase):

    def test_student_creation(self):
        student = Student.objects.create(
            student_id="STU101",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.assertEqual(student.name, "Rahul Kumar")
        self.assertEqual(student.student_id, "STU101")

    def test_duplicate_student_id(self):
        Student.objects.create(
            student_id="STU102",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Student.objects.create(
                    student_id="STU102",
                    name="Amit Kumar",
                    email="amit@gmail.com",
                    phone="9876543211",
                    course="Java",
                    address="Delhi"
                )

    def test_student_count(self):
        Student.objects.create(
            student_id="STU103",
            name="Ravi Kumar",
            email="ravi@gmail.com",
            phone="9876543212",
            course="Python",
            address="Jaipur"
        )

        Student.objects.create(
            student_id="STU104",
            name="Amit Kumar",
            email="amit@gmail.com",
            phone="9876543213",
            course="Java",
            address="Delhi"
        )

        self.assertEqual(Student.objects.count(), 2)

    def test_student_search(self):
        Student.objects.create(
            student_id="STU105",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        results = Student.objects.filter(name__icontains="Rahul")

        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first().name, "Rahul Kumar")

    def test_student_update(self):
        student = Student.objects.create(
            student_id="STU106",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        student.name = "Rahul Sharma"
        student.save()

        updated_student = Student.objects.get(id=student.id)

        self.assertEqual(updated_student.name, "Rahul Sharma")

    def test_student_delete(self):
        student = Student.objects.create(
            student_id="STU107",
            name="Amit Kumar",
            email="amit@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        student.delete()

        self.assertEqual(Student.objects.count(), 0)

    def test_add_student_invalid_email(self):
        user = User.objects.create_user(
            username="addstudentuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="add_student"
        )

        user.user_permissions.add(permission)

        self.client.login(
            username="addstudentuser",
            password="test12345"
        )

        response = self.client.post(
            reverse('add_student'),
            {
                'student_id': 'STU108',
                'name': 'Test Student',
                'email': 'invalid-email',
                'phone': '9876543210',
                'course': 'Python',
                'address': 'Jaipur'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 0)

    def test_add_student_invalid_email(self):
        response = self.client.post(
            reverse('add_student'),
            {
                'student_id': 'STU108',
                'name': 'Test Student',
                'email': 'invalid-email',
                'phone': '9876543210',
                'course': 'Python',
                'address': 'Jaipur'
            }
        )

        self.assertEqual(Student.objects.count(), 0)

    def test_add_student_duplicate_id(self):
        Student.objects.create(
            student_id="STU109",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        user = User.objects.create_user(
            username="duplicateuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="add_student"
        )

        user.user_permissions.add(permission)

        self.client.login(
            username="duplicateuser",
            password="test12345"
        )

        response = self.client.post(
            reverse('add_student'),
            {
                'student_id': 'STU109',
                'name': 'Amit Kumar',
                'email': 'amit@gmail.com',
                'phone': '9876543211',
                'course': 'Java',
                'address': 'Delhi'
            }
        )

        self.assertEqual(Student.objects.count(), 1)

    def test_add_student_invalid_phone(self):
        user = User.objects.create_user(
            username="phoneuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="add_student"
        )

        user.user_permissions.add(permission)

        self.client.login(
            username="phoneuser",
            password="test12345"
        )

        response = self.client.post(
            reverse('add_student'),
            {
                'student_id': 'STU110',
                'name': 'Test Student',
                'email': 'test@gmail.com',
                'phone': '12345',
                'course': 'Python',
                'address': 'Jaipur'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 0)

    def test_add_student_empty_required_field(self):
        user = User.objects.create_user(
            username="requireduser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="add_student"
        )

        user.user_permissions.add(permission)

        self.client.login(
            username="requireduser",
            password="test12345"
        )

        response = self.client.post(
            reverse('add_student'),
            {
                'student_id': 'STU111',
                'name': '',
                'email': 'test@gmail.com',
                'phone': '9876543210',
                'course': 'Python',
                'address': 'Jaipur'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Student.objects.count(), 0)


class LoginTest(TestCase):

    def test_login_success(self):
        User.objects.create_user(
            username="testuser",
            password="test12345"
        )

        response = self.client.post(
            reverse('login'),
            {
                'username': 'testuser',
                'password': 'test12345'
            }
        )

        self.assertRedirects(response, '/')

    def test_login_invalid_password(self):
        User.objects.create_user(
            username="testuser2",
            password="test12345"
        )

        response = self.client.post(
            reverse('login'),
            {
                'username': 'testuser2',
                'password': 'wrongpassword'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.wsgi_request.user.is_authenticated)

    def test_student_list_requires_login(self):
        response = self.client.get(reverse('student_list'))

        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('student_list')}"
        )

    def test_student_list_access_after_login(self):
        user = User.objects.create_user(
            username="studentviewer",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="view_student"
        )

        group = Group.objects.create(name="Test Viewers")
        group.permissions.add(permission)
        user.groups.add(group)

        self.client.login(
            username="studentviewer",
            password="test12345"
        )

        response = self.client.get(reverse('student_list'))

        self.assertEqual(response.status_code, 200)

    def test_user_without_edit_permission(self):
        user = User.objects.create_user(
            username="noedituser",
            password="test12345"
        )

        student = Student.objects.create(
            student_id="STU112",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.client.login(
            username="noedituser",
            password="test12345"
        )

        response = self.client.get(
            reverse('edit_student', args=[student.id])
        )

        self.assertEqual(response.status_code, 403)

    def test_user_without_delete_permission(self):
        user = User.objects.create_user(
            username="nodeleteuser",
            password="test12345"
        )

        student = Student.objects.create(
            student_id="STU113",
            name="Amit Kumar",
            email="amit@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.client.login(
            username="nodeleteuser",
            password="test12345"
        )

        response = self.client.get(
            reverse('delete_student', args=[student.id])
        )

        self.assertEqual(response.status_code, 403)

        self.assertTrue(
            Student.objects.filter(id=student.id).exists()
        )

    def test_csv_export_with_permission(self):
        user = User.objects.create_user(
            username="csvuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="view_student"
        )

        user.user_permissions.add(permission)

        self.client.login(
            username="csvuser",
            password="test12345"
        )

        response = self.client.get(
            reverse('export_students_csv')
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response['Content-Type'],
            'text/csv'
        )


    def test_logout(self):
        User.objects.create_user(
            username="logoutuser",
            password="test12345"
        )

        self.client.login(
            username="logoutuser",
            password="test12345"
        )

        response = self.client.post(reverse('logout'))

        self.assertRedirects(response, reverse('login'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_dashboard_access_after_login(self):
        User.objects.create_user(
            username="dashboarduser",
            password="test12345"
        )

        self.client.login(
            username="dashboarduser",
            password="test12345"
        )

        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)

    def test_dashboard_analytics(self):
        User.objects.create_user(
            username="analyticsuser",
            password="test12345"
        )

        Student.objects.create(
            student_id="STU201",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        Student.objects.create(
            student_id="STU202",
            name="Amit Kumar",
            email="amit@gmail.com",
            phone="9876543211",
            course="Java",
            address="Delhi"
        )

        self.client.login(
            username="analyticsuser",
            password="test12345"
        )

        response = self.client.get(reverse('dashboard'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['total_students'], 2)
        self.assertEqual(len(response.context['recent_students']), 2)

    def test_student_detail_page(self):
        user = User.objects.create_user(
            username="detailuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="view_student"
        )

        user.user_permissions.add(permission)

        student = Student.objects.create(
            student_id="STU301",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.client.login(
            username="detailuser",
            password="test12345"
        )

        response = self.client.get(
            reverse('student_detail', args=[student.id])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Rahul Kumar")

    def test_edit_student_success(self):
        user = User.objects.create_user(
            username="edituser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="change_student"
        )

        user.user_permissions.add(permission)

        student = Student.objects.create(
            student_id="STU401",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.client.login(
            username="edituser",
            password="test12345"
        )

        response = self.client.post(
            reverse('edit_student', args=[student.id]),
            {
                'student_id': 'STU401',
                'name': 'Rahul Sharma',
                'email': 'rahul@gmail.com',
                'phone': '9876543210',
                'course': 'Python',
                'address': 'Jaipur'
            }
        )

        student.refresh_from_db()

        self.assertEqual(student.name, 'Rahul Sharma')
        self.assertEqual(response.status_code, 302)

    def test_delete_student_success(self):
        user = User.objects.create_user(
            username="deleteuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="delete_student"
        )

        user.user_permissions.add(permission)

        student = Student.objects.create(
            student_id="STU501",
            name="Amit Kumar",
            email="amit@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.client.login(
            username="deleteuser",
            password="test12345"
        )

        response = self.client.post(
            reverse('delete_student', args=[student.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Student.objects.filter(id=student.id).exists()
        )

    def test_add_student_success(self):
        user = User.objects.create_user(
            username="addsuccessuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="add_student"
        )

        user.user_permissions.add(permission)

        self.client.login(
            username="addsuccessuser",
            password="test12345"
        )

        response = self.client.post(
            reverse('add_student'),
            {
                'student_id': 'STU601',
                'name': 'Ravi Kumar',
                'email': 'ravi@gmail.com',
                'phone': '9876543210',
                'course': 'Python',
                'address': 'Jaipur'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Student.objects.filter(student_id='STU601').exists()
        )


    def test_student_search_view(self):
        user = User.objects.create_user(
            username="searchuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="view_student"
        )

        user.user_permissions.add(permission)

        Student.objects.create(
            student_id="STU701",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        Student.objects.create(
            student_id="STU702",
            name="Amit Kumar",
            email="amit@gmail.com",
            phone="9876543211",
            course="Java",
            address="Delhi"
        )

        self.client.login(
            username="searchuser",
            password="test12345"
        )

        response = self.client.get(
            reverse('student_list'),
            {'q': 'Rahul'}
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Rahul Kumar')
        self.assertNotContains(response, 'Amit Kumar')

    def test_student_pagination(self):
        user = User.objects.create_user(
            username="pageuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="view_student"
        )

        user.user_permissions.add(permission)

        for i in range(15):
            Student.objects.create(
                student_id=f"PAGE{i}",
                name=f"Student {i}",
                email=f"student{i}@gmail.com",
                phone="9876543210",
                course="Python",
                address="Jaipur"
            )

        self.client.login(
            username="pageuser",
            password="test12345"
        )

        response = self.client.get(reverse('student_list'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.context['students']), 10)

        response_page_2 = self.client.get(
            reverse('student_list'),
            {'page': 2}
        )

        self.assertEqual(
            len(response_page_2.context['students']),
            5
        )

    def test_csv_export_contains_student_data(self):
        user = User.objects.create_user(
            username="csvcontentuser",
            password="test12345"
        )

        permission = Permission.objects.get(
            codename="view_student"
        )

        user.user_permissions.add(permission)

        Student.objects.create(
            student_id="STU801",
            name="Rahul Kumar",
            email="rahul@gmail.com",
            phone="9876543210",
            course="Python",
            address="Jaipur"
        )

        self.client.login(
            username="csvcontentuser",
            password="test12345"
        )

        response = self.client.get(
            reverse('export_students_csv')
        )

        self.assertEqual(response.status_code, 200)

        csv_content = response.content.decode('utf-8')

        self.assertIn('Rahul Kumar', csv_content)
        self.assertIn('rahul@gmail.com', csv_content)