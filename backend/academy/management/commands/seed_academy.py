# backend/academy/management/commands/seed_academy.py
import datetime
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from academy.models import Department, Classroom, Course
from scheduler.models import TimeSlot

User = get_user_model()

class Command(BaseCommand):
    help = 'Seeds the database with realistic academic data for Tscheduler testing.'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Starting database seeding...'))

        # ----------------------------------------------------
        # 1. Clear Existing Data (Optional but recommended for consistency)
        # ----------------------------------------------------
        self.stdout.write('Clearing old records...')
        Course.objects.all().delete()
        Department.objects.all().delete()
        Classroom.objects.all().delete()
        TimeSlot.objects.all().delete()
        # Keep superusers, but clean up seeded test faculty
        User.objects.filter(email__endswith='@tscheduler.edu').delete()

        # ----------------------------------------------------
        # 2. Seed Faculty Members (Users)
        # ----------------------------------------------------
        self.stdout.write('Creating faculty users...')
        faculty_data = [
            {'email': 'alan.turing@tscheduler.edu', 'username': 'aturing', 'first_name': 'Alan', 'last_name': 'Turing'},
            {'email': 'grace.hopper@tscheduler.edu', 'username': 'ghopper', 'first_name': 'Grace', 'last_name': 'Hopper'},
            {'email': 'ada.lovelace@tscheduler.edu', 'username': 'alovelace', 'first_name': 'Ada', 'last_name': 'Lovelace'},
            {'email': 'richard.feynman@tscheduler.edu', 'username': 'rfeynman', 'first_name': 'Richard', 'last_name': 'Feynman'},
            {'email': 'marie.curie@tscheduler.edu', 'username': 'mcurie', 'first_name': 'Marie', 'last_name': 'Curie'},
        ]
        
        faculty_instances = []
        for data in faculty_data:
            user = User.objects.create_user(
                email=data['email'],
                username=data['username'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                role='FACULTY',
                password='PasswordTest123!'
            )
            faculty_instances.append(user)

        # Create one HOD user for Testing
        hod_user = User.objects.create_user(
            email='hod.cs@tscheduler.edu',
            username='hod_cs',
            first_name='Margaret',
            last_name='Hamilton',
            role='HOD',
            password='PasswordTest123!'
        )

        self.stdout.write(self.style.SUCCESS(f'Created {len(faculty_instances)} Faculty and 1 HOD.'))

        # ----------------------------------------------------
        # 3. Seed Departments
        # ----------------------------------------------------
        self.stdout.write('Creating departments...')
        cs_dept = Department.objects.create(name='Computer Science', code='CS', hod=hod_user)
        physics_dept = Department.objects.create(name='Physics & Science', code='PHY')
        math_dept = Department.objects.create(name='Mathematics', code='MATH')

        self.stdout.write(self.style.SUCCESS('Created Departments.'))

        # ----------------------------------------------------
        # 4. Seed Classrooms
        # ----------------------------------------------------
        self.stdout.write('Creating classrooms...')
        classrooms = [
            {'room_number': 'Room 101', 'room_type': 'THEORY', 'capacity': 60},
            {'room_number': 'Room 102', 'room_type': 'THEORY', 'capacity': 45},
            {'room_number': 'Seminar Hall A', 'room_type': 'SEMINAR', 'capacity': 120},
            {'room_number': 'Turing Lab', 'room_type': 'LAB', 'capacity': 40},
            {'room_number': 'Curie Lab', 'room_type': 'LAB', 'capacity': 30},
        ]
        
        for room in classrooms:
            Classroom.objects.create(**room)

        self.stdout.write(self.style.SUCCESS(f'Created {len(classrooms)} Classrooms.'))

        # ----------------------------------------------------
        # 5. Seed Courses
        # ----------------------------------------------------
        self.stdout.write('Creating courses...')
        courses = [
            # CS Courses
            {'department': cs_dept, 'code': 'CS101', 'title': 'Introduction to Computer Science', 'credits': 4, 'instructor': faculty_instances[0]},
            {'department': cs_dept, 'code': 'CS202', 'title': 'Data Structures & Algorithms', 'credits': 4, 'instructor': faculty_instances[1]},
            {'department': cs_dept, 'code': 'CS303', 'title': 'Operating Systems', 'credits': 3, 'instructor': faculty_instances[2]},
            
            # Physics Courses
            {'department': physics_dept, 'code': 'PHY101', 'title': 'Classical Mechanics', 'credits': 3, 'instructor': faculty_instances[3]},
            {'department': physics_dept, 'code': 'PHY201', 'title': 'Quantum Foundations', 'credits': 4, 'instructor': faculty_instances[4]},
            
            # Math Courses
            {'department': math_dept, 'code': 'MATH101', 'title': 'Calculus I', 'credits': 4, 'instructor': faculty_instances[2]},
            {'department': math_dept, 'code': 'MATH201', 'title': 'Linear Algebra', 'credits': 3, 'instructor': faculty_instances[0]},
        ]

        for course_data in courses:
            Course.objects.create(**course_data)

        self.stdout.write(self.style.SUCCESS(f'Created {len(courses)} Courses.'))

        # ----------------------------------------------------
        # 6. Seed TimeSlots
        # ----------------------------------------------------
        self.stdout.write('Creating weekly timeslots...')
        days = ['MON', 'TUE', 'WED', 'THU', 'FRI']
        
        # Standard 3-slot day structure (Morning, Midday, Afternoon)
        slots = [
            (datetime.time(9, 0), datetime.time(10, 30)),
            (datetime.time(10, 45), datetime.time(12, 15)),
            (datetime.time(13, 30), datetime.time(15, 0)),
        ]

        slots_created = 0
        for day in days:
            for start, end in slots:
                TimeSlot.objects.create(day=day, start_time=start, end_time=end)
                slots_created += 1

        self.stdout.write(self.style.SUCCESS(f'Created {slots_created} weekly TimeSlots.'))
        self.stdout.write(self.style.SUCCESS('Successfully seeded database playground! 🚀'))