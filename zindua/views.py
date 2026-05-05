# zindua/views.py
from django.shortcuts import render


def home(request):
    stats = [
        {'label': 'Students Trained', 'value': '2,500+'},
        {'label': 'Programmes', 'value': '12'},
        {'label': 'Instructors', 'value': '30+'},
        {'label': 'Years Running', 'value': '5'},
    ]

    featured_programmes = [
        {
            'name': 'Software Engineering',
            'description': 'Learn to build real-world web and mobile applications from scratch.',
            'duration': '12 months',
            'level': 'Beginner',
        },
        {
            'name': 'Data Science',
            'description': 'Analyse data, build models, and extract insights that drive decisions.',
            'duration': '9 months',
            'level': 'Intermediate',
        },
        {
            'name': 'UI/UX Design',
            'description': 'Design beautiful and user-friendly digital products and interfaces.',
            'duration': '6 months',
            'level': 'Beginner',
        },
    ]

    context = {
        'page_title': 'Home',
        'stats': stats,
        'featured_programmes': featured_programmes,
    }
    return render(request, 'zindua/home.html', context)


def about(request):
    team = [
        {
            'name': 'Amina Odhiambo',
            'role': 'Founder & CEO',
            'bio': 'Passionate about making tech education accessible to all Africans.',
        },
        {
            'name': 'Brian Kamau',
            'role': 'Lead Instructor',
            'bio': 'Full-stack developer with 10+ years experience. Loves teaching.',
        },
        {
            'name': 'Cynthia Wanjiru',
            'role': 'Head of Curriculum',
            'bio': 'Designs learning paths that are practical and industry-relevant.',
        },
        {
            'name': 'David Otieno',
            'role': 'Student Success Manager',
            'bio': 'Ensures every student gets the support they need to succeed.',
        },
    ]

    values = [
        {'title': 'Accessibility', 'desc': 'Quality tech education should be available to everyone, regardless of background.'},
        {'title': 'Practicality', 'desc': 'We teach skills that employers actually want. No fluff, just results.'},
        {'title': 'Community', 'desc': 'Learning together is better. Our alumni network is our greatest asset.'},
        {'title': 'Excellence', 'desc': 'We hold ourselves and our students to the highest standards.'},
    ]

    context = {
        'page_title': 'About Us',
        'team': team,
        'values': values,
        'school_info': {
            'founded': 2019,
            'location': 'Nairobi, Kenya',
            'mission': 'To train the next generation of African tech talent through practical, industry-focused education.',
        }
    }
    return render(request, 'zindua/about.html', context)


def programmes(request):
    all_programmes = [
        {
            'name': 'Software Engineering',
            'description': 'A comprehensive programme covering HTML, CSS, JavaScript, Python, Django, React, and databases. You will build 5 real projects by the end.',
            'duration': '12 months',
            'level': 'Beginner',
            'topics': ['HTML & CSS', 'JavaScript', 'Python', 'Django', 'React', 'Databases', 'Git & GitHub'],
            'fee': 'KES 120,000',
        },
        {
            'name': 'Data Science & ML',
            'description': 'Master Python for data analysis, machine learning, and data visualisation. Work with real datasets from African industries.',
            'duration': '9 months',
            'level': 'Intermediate',
            'topics': ['Python', 'Pandas', 'NumPy', 'Machine Learning', 'Visualisation', 'SQL'],
            'fee': 'KES 100,000',
        },
        {
            'name': 'UI/UX Design',
            'description': 'Learn the full design process: research, wireframing, prototyping, and handoff. Design for real African users.',
            'duration': '6 months',
            'level': 'Beginner',
            'topics': ['Figma', 'User Research', 'Wireframing', 'Prototyping', 'Design Systems', 'Accessibility'],
            'fee': 'KES 80,000',
        },
        {
            'name': 'Cybersecurity',
            'description': 'Understand how attackers think and how to defend systems. Covers networking, ethical hacking, and security best practices.',
            'duration': '9 months',
            'level': 'Intermediate',
            'topics': ['Networking', 'Linux', 'Ethical Hacking', 'OWASP', 'Incident Response', 'Cryptography'],
            'fee': 'KES 110,000',
        },
        {
            'name': 'Cloud & DevOps',
            'description': 'Learn to build, deploy, and scale applications using AWS, Docker, Kubernetes, and CI/CD pipelines.',
            'duration': '6 months',
            'level': 'Advanced',
            'topics': ['AWS', 'Docker', 'Kubernetes', 'Terraform', 'CI/CD', 'Monitoring'],
            'fee': 'KES 90,000',
        },
        {
            'name': 'Mobile Development',
            'description': 'Build Android and iOS apps using React Native. Ship your own app to the Play Store by the end of the programme.',
            'duration': '8 months',
            'level': 'Beginner',
            'topics': ['React Native', 'Expo', 'REST APIs', 'Firebase', 'App Store Deployment'],
            'fee': 'KES 95,000',
        },
    ]

    context = {
        'page_title': 'Our Programmes',
        'programmes': all_programmes,
        'total_count': len(all_programmes),
    }
    return render(request, 'zindua/programmes.html', context)


def contact(request):
    message_sent = False

    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')
        message_sent = True

    context = {
        'page_title': 'Contact Us',
        'message_sent': message_sent,
        'contact_details': {
            'address': 'Westlands, Nairobi, Kenya',
            'phone': '+254 700 000 000',
            'email': 'hello@zindua.school',
            'hours': 'Mon - Fri, 8am - 6pm EAT',
        }
    }
    return render(request, 'zindua/contact.html', context)