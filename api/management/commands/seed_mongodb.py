"""
Management command to seed MongoDB with portfolio data
"""
from django.core.management.base import BaseCommand
from api.mongodb import mongodb


class Command(BaseCommand):
    help = 'Seeds MongoDB with initial portfolio data'

    def handle(self, *args, **kwargs):
        db = mongodb.db

        # Clear existing data
        self.stdout.write('Clearing existing data...')
        db.portfolio.delete_many({})

        # Portfolio data
        portfolio_data = {
            'personal_info': {
                'name': 'Ratan Kumar Majhi',
                'title': 'Python & Django Developer | ML Enthusiast',
                'email': 'ratanmajhi1203@gmail.com',
                'phone': '+91-7477431203',
                'location': {
                    'village': 'Purunda',
                    'post': 'Negua',
                    'police_station': 'Egra',
                    'district': 'Purba Medinipur',
                    'state': 'West Bengal',
                    'country': 'India',
                    'pin': '721448'
                },
                'github': 'https://github.com/ratankumar03',
                'linkedin': 'https://www.linkedin.com/in/ratan-kumar-majhi-893521248/',
                'profile_summary': 'To work on an expanding job profile that provides an opportunity to enhance my technical skills and knowledge, could provide me with insight into new aspects that would be helpful for my career.',
            },

            'skills': {
                'technical': [
                    {
                        'name': 'Python',
                        'icon': '🐍',
                        'proficiency': 90,
                        'category': 'Programming'
                    },
                    {
                        'name': 'Django',
                        'icon': '🎯',
                        'proficiency': 85,
                        'category': 'Framework'
                    },
                    {
                        'name': 'Machine Learning',
                        'icon': '🤖',
                        'proficiency': 80,
                        'category': 'AI/ML'
                    },
                    {
                        'name': 'Deep Learning',
                        'icon': '🧠',
                        'proficiency': 75,
                        'category': 'AI/ML'
                    },
                    {
                        'name': 'SQL',
                        'icon': '🗄️',
                        'proficiency': 85,
                        'category': 'Database'
                    },
                    {
                        'name': 'MongoDB',
                        'icon': 'MongoDB',
                        'proficiency': 80,
                        'category': 'Database'
                    },
                    {
                        'name': 'Java',
                        'icon': '☕',
                        'proficiency': 70,
                        'category': 'Programming'
                    },
                    {
                        'name': 'HTML',
                        'icon': '📄',
                        'proficiency': 90,
                        'category': 'Web'
                    },
                    {
                        'name': 'CSS',
                        'icon': '🎨',
                        'proficiency': 85,
                        'category': 'Web'
                    },
                ],
                'tools': [
                    {
                        'name': 'Power BI',
                        'icon': '📊',
                        'category': 'Analytics'
                    },
                    {
                        'name': 'Excel',
                        'icon': '📈',
                        'category': 'Analytics'
                    },
                    {
                        'name': 'Cisco Packet Tracer',
                        'icon': '🌐',
                        'category': 'Networking'
                    },
                    {
                        'name': 'NetSim',
                        'icon': 'dY?',
                        'category': 'Networking'
                    },
                    {
                        'name': 'Cisco Server',
                        'icon': '🖥️',
                        'category': 'Networking'
                    },
                    {
                        'name': 'Cisco IOT',
                        'icon': '📡',
                        'category': 'IoT'
                    },
                ],
                'concepts': ['OOP', 'Data Structures', 'Algorithms', 'REST API', 'Database Design']
            },

            'experience': [
                {
                    'id': 1,
                    'company': 'Content Catalyst LLP',
                    'location': 'Kolkata, India',
                    'position': 'Technical Researcher',
                    'employment_type': 'Full-time',
                    'start_date': 'Sep 2024',
                    'end_date': 'Present',
                    'is_current': True,
                    'responsibilities': [
                        'Worked with Python, SQL, NoSQL to clean, process, and analyze datasets.',
                        'Utilized ML and AI libraries (such as Pandas, NumPy, Scikit-learn, and TensorFlow) for predictive modeling and data visualization.'
                    ],
                    'technologies': ['Python', 'SQL', 'NoSQL', 'Pandas', 'NumPy', 'Scikit-learn', 'TensorFlow']
                }
            ],

            'projects': {
                'personal': [
                    {
                        'id': 1,
                        'name': 'Stock Analysis Pro',
                        'description': 'Django-based stock analysis web application integrating Python, MongoDB, and external APIs for real-time stock tracking and portfolio analytics.',
                        'technologies': ['Django', 'Python', 'MongoDB', 'Plotly', 'HTML', 'CSS'],
                        'features': [
                            'Real-time stock tracking',
                            'Portfolio analytics',
                            'Interactive dashboard with Plotly',
                            'Financial data visualization'
                        ],
                        'github': 'https://github.com/ratankumar03/stock-analysis-pro',
                        'image': '/assets/projects/stock-analysis.jpg'
                    },
                    {
                        'id': 2,
                        'name': 'OpinionPulse',
                        'description': 'Online Polling Web Application with full-featured polling system using Django, SQLite, and Bootstrap.',
                        'technologies': ['Django', 'SQLite', 'Bootstrap', 'CSS'],
                        'features': [
                            'Poll creation and editing',
                            'Real-time vote tracking',
                            'Permission-based access',
                            'Dynamic result visualization',
                            'User authentication'
                        ],
                        'github': 'https://github.com/ratankumar03/opinion-pulse',
                        'image': '/assets/projects/opinion-pulse.jpg'
                    }
                ],
                'group': [
                    {
                        'id': 1,
                        'name': 'Intrusion Detection System',
                        'duration': 'Jan 2024 – Jun 2024',
                        'description': 'Machine Learning project developing an advanced intrusion detection system using unsupervised ML algorithms for real-time network security.',
                        'technologies': ['Python', 'K-Means', 'DBSCAN', 'Scikit-learn', 'Pandas'],
                        'achievements': [
                            'Achieved 85% detection accuracy',
                            'Used unsupervised ML techniques (K-Means and DBSCAN)',
                            'Real-time network security monitoring'
                        ],
                        'github': 'https://github.com/ratankumar03/intrusion-detection',
                        'image': '/assets/projects/intrusion-detection.jpg'
                    },
                    {
                        'id': 2,
                        'name': 'Bank Fund Transfer System',
                        'duration': 'Feb 2024 – May 2024',
                        'description': 'Full-stack web development project: A secure bank fund transfer system developed using Django framework.',
                        'technologies': ['Django', 'SQLite', 'HTML', 'CSS', 'JavaScript'],
                        'achievements': [
                            'Built with Django and SQLite',
                            'Zero errors in testing',
                            'Stable data handling',
                            'Secure transaction processing'
                        ],
                        'github': 'https://github.com/ratankumar03/bank-transfer',
                        'image': '/assets/projects/bank-transfer.jpg'
                    },
                    {
                        'id': 3,
                        'name': 'Early Detection of Alzheimer\'s Disease',
                        'duration': 'Jul 2023 – Nov 2023',
                        'description': 'Machine Learning project using supervised learning techniques for early Alzheimer\'s disease detection.',
                        'technologies': ['Python', 'Random Forest', 'SVM', 'SMOTE', 'Pandas'],
                        'achievements': [
                            'Processed 1,000+ records with 132 features',
                            'Achieved 87% accuracy using Random Forest and SVM',
                            'Used SMOTE for minority class oversampling',
                            'Improved model balance by 40%'
                        ],
                        'github': 'https://github.com/ratankumar03/alzheimer-detection',
                        'image': '/assets/projects/alzheimer.jpg'
                    }
                ]
            },

            'education': [
                {
                    'id': 1,
                    'degree': 'Master of Computer Application (MCA)',
                    'institution': 'B. P. Poddar Institute of Management and Technology',
                    'university': 'MAKAUT',
                    'location': 'Kolkata, West Bengal, India',
                    'duration': '2022-2024',
                    'grade': 'CGPA: 7.91',
                    'type': 'masters'
                },
                {
                    'id': 2,
                    'degree': 'Bachelor of Computer Applications (BCA)',
                    'institution': 'Prabhat Kumar College, Contai',
                    'university': 'Vidyasagar University (V.U.)',
                    'location': 'Contai, West Bengal, India',
                    'duration': '2019-2022',
                    'grade': '90.05%',
                    'type': 'bachelors'
                },
                {
                    'id': 3,
                    'degree': 'Higher Secondary (Class XII)',
                    'institution': 'Negua Sundar Narayan High School',
                    'board': 'WBCHSE Board',
                    'location': 'Egra, West Bengal, India',
                    'year': '2019',
                    'grade': '75.8%',
                    'type': 'higher_secondary'
                },
                {
                    'id': 4,
                    'degree': 'Secondary (Class X)',
                    'institution': 'Negua Sundar Narayan High School',
                    'board': 'WBBSE Board',
                    'location': 'Egra, West Bengal, India',
                    'year': '2017',
                    'grade': '51.42%',
                    'type': 'secondary'
                }
            ],

            'certifications': [
                {
                    'id': 1,
                    'title': 'Full Stack Web Development with Django',
                    'issuer': 'Ardent Computech Pvt. Ltd.',
                    'duration': 'Feb 2024 – May 2024',
                    'description': 'Comprehensive training in Django framework for full-stack development'
                },
                {
                    'id': 2,
                    'title': 'Web Development Training',
                    'issuer': 'Techinnovator Training',
                    'duration': 'Apr 2022 – July 2022',
                    'description': 'Training modules: HTML, CSS, Bootstrap, SQL and PHP',
                    'modules': ['HTML', 'CSS', 'Bootstrap', 'SQL', 'PHP']
                },
                {
                    'id': 3,
                    'title': 'Information Technology Application',
                    'issuer': 'Certification Authority',
                    'duration': 'Apr 2017 – July 2017',
                    'description': 'Fundamental IT skills and applications'
                }
            ],

            'achievements': [
                {
                    'id': 1,
                    'title': 'Elite with Silver Award',
                    'organization': 'NPTEL (SWAYAM)',
                    'description': 'Secured Elite with Silver Award in NPTEL Online Certification conducted by SWAYAM NPTEL',
                    'year': '2024'
                },
                {
                    'id': 2,
                    'title': 'Cultural Fest Team Member',
                    'organization': 'Elixir\'23 - BPPIMT',
                    'description': 'Discipline Team Member at Elixir\'23 Cultural Fest of BPPIMT',
                    'year': '2023'
                }
            ]
        }

        # Insert portfolio data
        self.stdout.write('Inserting portfolio data...')
        result = db.portfolio.insert_one(portfolio_data)

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded MongoDB with portfolio data!'))
        self.stdout.write(self.style.SUCCESS(f'Document ID: {result.inserted_id}'))
