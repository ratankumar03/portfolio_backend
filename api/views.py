from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action, parser_classes
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from .models import ContactMessage, VisitorLog
from .serializers import ContactMessageSerializer, VisitorLogSerializer
from .mongodb import mongodb
from django.core.mail import send_mail
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from bson import ObjectId
import requests
import os
import json
import uuid
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
import secrets


class ContactMessageViewSet(viewsets.ModelViewSet):
    """ViewSet for contact messages"""
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            contact_message = serializer.save()

            # Send email notification to admin
            try:
                subject = f"New Contact Message from {contact_message.name}"
                message = f"""
New contact form submission:

Name: {contact_message.name}
Email: {contact_message.email}
Subject: {contact_message.subject}

Message:
{contact_message.message}

Submitted at: {contact_message.created_at}
                """

                send_mail(
                    subject=subject,
                    message=message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.ADMIN_EMAIL],
                    fail_silently=False,
                )
            except Exception as e:
                print(f"Error sending email: {e}")

            return Response({
                'message': 'Thank you for your message! I will get back to you soon.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


def fetch_github_repos(username='ratankumar03'):
    """Fetch repositories from GitHub API"""
    # List of repo names to exclude from GitHub fetch (already in manual projects or group projects)
    excluded_repos = [
        # Group projects
        'intrusion-detection-system',
        'bank-fund-transfer-system',
        'alzheimer-detection',
        'early-detection-alzheimer',
        # Manual personal projects (already defined above)
        'stock-analysis-pro',
        'opinion-pulse'
    ]

    try:
        url = f'https://api.github.com/users/{username}/repos'
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            repos = response.json()
            github_projects = []

            for repo in repos:
                # Skip forked repositories
                if repo.get('fork'):
                    continue

                # Skip excluded repositories (group projects and manual personal projects)
                if repo['name'].lower() in excluded_repos:
                    continue

                # Extract technologies from language
                technologies = []
                if repo.get('language'):
                    technologies.append(repo['language'])

                # Extract topics as additional technologies
                if repo.get('topics'):
                    technologies.extend(repo['topics'][:4])  # Limit to 4 topics

                github_project = {
                    'id': f'gh-{repo["id"]}',
                    'name': repo['name'].replace('-', ' ').title(),
                    'description': repo['description'] or 'No description available',
                    'technologies': technologies or ['GitHub'],
                    'features': [
                        f"⭐ {repo['stargazers_count']} stars" if repo['stargazers_count'] > 0 else None,
                        f"🔀 {repo['forks_count']} forks" if repo['forks_count'] > 0 else None,
                        f"Last updated: {repo['updated_at'][:10]}"
                    ],
                    'github': repo['html_url'],
                    'image': '/assets/projects/github-default.jpg'
                }

                # Filter out None values from features
                github_project['features'] = [f for f in github_project['features'] if f is not None]

                github_projects.append(github_project)

            return github_projects
        else:
            return []
    except Exception as e:
        print(f"Error fetching GitHub repos: {e}")
        return []


@api_view(['GET'])
def get_portfolio_data(request):
    """API endpoint to get all portfolio data"""

    # Load custom admin-edited data if exists
    custom_data = {}
    data_file_path = os.path.join(settings.BASE_DIR, 'custom_portfolio_data.json')
    if os.path.exists(data_file_path):
        try:
            with open(data_file_path, 'r', encoding='utf-8') as f:
                custom_data = json.load(f)
        except:
            pass

    # Manual personal projects (from database/hardcoded)
    manual_personal_projects = [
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
    ]

    # Fetch GitHub repositories
    github_projects = fetch_github_repos('ratankumar03')

    # Combine manual projects with GitHub projects (GitHub projects come after manual ones)
    all_personal_projects = manual_personal_projects + github_projects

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
            ],
            'concepts': ['OOP', 'Data Structures', 'Algorithms', 'REST API', 'Database Design']
        },
        
        'experience': [
            {
                'id': 1,
                'company': 'Content Catalyst LLP',
                'location': 'Kolkata, India',
                'position': 'Training and Development Executive',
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
            'personal': all_personal_projects,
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

    # Merge custom admin-edited data (overrides defaults)
    # Handle skills sections specially for deep merging
    if 'technical_skills' in custom_data:
        portfolio_data['skills']['technical'] = custom_data['technical_skills']
    if 'tools' in custom_data:
        portfolio_data['skills']['tools'] = custom_data['tools']
    if 'key_concepts' in custom_data:
        portfolio_data['skills']['concepts'] = custom_data['key_concepts']

    # Handle skills headings (for customizable section headings)
    if 'skills_headings' in custom_data:
        portfolio_data['skills_headings'] = custom_data['skills_headings']

    # Handle home content (for customizable home section)
    if 'home_content' in custom_data:
        portfolio_data['home_content'] = custom_data['home_content']

    # Handle about content (for customizable about section)
    if 'about_content' in custom_data:
        portfolio_data['about_content'] = custom_data['about_content']

    # Handle experience content (for customizable experience section)
    if 'experience_content' in custom_data:
        portfolio_data['experience_content'] = custom_data['experience_content']

    # Handle projects content (for customizable projects section)
    if 'projects_content' in custom_data:
        portfolio_data['projects_content'] = custom_data['projects_content']

    # Handle education content (for customizable education section)
    if 'education_content' in custom_data:
        portfolio_data['education_content'] = custom_data['education_content']

    # Update other sections (shallow merge for top-level keys)
    for key, value in custom_data.items():
        if key not in ['technical_skills', 'tools', 'key_concepts', 'skills_headings', 'home_content', 'about_content', 'experience_content', 'projects_content', 'education_content']:
            portfolio_data[key] = value

    return Response(portfolio_data)


@api_view(['POST'])
def log_visitor(request):
    """Log website visitor"""
    ip_address = request.META.get('REMOTE_ADDR')
    user_agent = request.META.get('HTTP_USER_AGENT', '')
    page_visited = request.data.get('page', 'home')
    
    VisitorLog.objects.create(
        ip_address=ip_address,
        user_agent=user_agent,
        page_visited=page_visited
    )
    
    return Response({'status': 'logged'}, status=status.HTTP_201_CREATED)


@api_view(['GET'])
def get_visitor_stats(request):
    """Get visitor statistics"""
    total_visitors = VisitorLog.objects.count()
    return Response({
        'total_visitors': total_visitors
    })


@api_view(['POST'])
def admin_login(request):
    """Admin login endpoint for superuser authentication"""
    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response({
            'success': False,
            'error': 'Username and password are required'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Authenticate user
    user = authenticate(username=username, password=password)

    if user is not None and user.is_superuser:
        # Generate or get token
        token, created = Token.objects.get_or_create(user=user)

        return Response({
            'success': True,
            'token': token.key,
            'username': user.username,
            'message': 'Login successful'
        }, status=status.HTTP_200_OK)
    else:
        return Response({
            'success': False,
            'error': 'Invalid credentials or not a superuser'
        }, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
def update_portfolio_data(request):
    """Update portfolio data (admin only)"""
    # Verify admin token
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Token '):
        return Response({
            'success': False,
            'error': 'Unauthorized'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token_key = auth_header.split(' ')[1]

    try:
        token = Token.objects.get(key=token_key)
        if not token.user.is_superuser:
            return Response({
                'success': False,
                'error': 'Not authorized'
            }, status=status.HTTP_403_FORBIDDEN)
    except Token.DoesNotExist:
        return Response({
            'success': False,
            'error': 'Invalid token'
        }, status=status.HTTP_401_UNAUTHORIZED)

    # Get update data
    section = request.data.get('section')  # 'skills', 'experience', etc.
    data = request.data.get('data')

    if not section or not data:
        return Response({
            'success': False,
            'error': 'Section and data are required'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Save to JSON file for persistence
    try:
        # Path to save custom data
        data_file_path = os.path.join(settings.BASE_DIR, 'custom_portfolio_data.json')

        # Load existing data
        custom_data = {}
        if os.path.exists(data_file_path):
            with open(data_file_path, 'r', encoding='utf-8') as f:
                custom_data = json.load(f)

        # Update the specific section
        custom_data[section] = data

        # Save back to file
        with open(data_file_path, 'w', encoding='utf-8') as f:
            json.dump(custom_data, f, indent=2, ensure_ascii=False)

        # Also try to update MongoDB if available
        try:
            db = mongodb.db
            db.portfolio.update_one(
                {},
                {'$set': {section: data}},
                upsert=True
            )
        except:
            pass  # MongoDB optional

        return Response({
            'success': True,
            'message': f'{section} updated successfully'
        }, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({
            'success': False,
            'error': str(e)
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_skill_image(request):
    """Upload skill background image (admin only)"""
    # Verify admin token
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Token '):
        return Response({
            'success': False,
            'error': 'Unauthorized'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token_key = auth_header.split(' ')[1]

    try:
        token = Token.objects.get(key=token_key)
        if not token.user.is_superuser:
            return Response({
                'success': False,
                'error': 'Not authorized'
            }, status=status.HTTP_403_FORBIDDEN)
    except Token.DoesNotExist:
        return Response({
            'success': False,
            'error': 'Invalid token'
        }, status=status.HTTP_401_UNAUTHORIZED)

    # Handle file upload
    if 'image' not in request.FILES:
        return Response({
            'success': False,
            'error': 'No image provided'
        }, status=status.HTTP_400_BAD_REQUEST)

    image = request.FILES['image']
    skill_id = request.data.get('skill_id')
    image_type = request.data.get('image_type', 'background')  # 'icon' or 'background'

    # Save to frontend/public/assets/icons/
    # Get the path relative to backend
    frontend_icons_path = os.path.join(
        settings.BASE_DIR.parent,
        'frontend',
        'public',
        'assets',
        'icons'
    )

    # Create directory if it doesn't exist
    os.makedirs(frontend_icons_path, exist_ok=True)

    # Generate unique filename based on type
    file_extension = os.path.splitext(image.name)[1]
    if image_type == 'icon':
        filename = f'skill_{skill_id}_icon{file_extension}'
    else:
        filename = f'skill_{skill_id}_bg{file_extension}'

    # Save file
    fs = FileSystemStorage(location=frontend_icons_path)
    saved_filename = fs.save(filename, image)

    # Return URL relative to frontend public folder
    image_url = f'/assets/icons/{saved_filename}'

    return Response({
        'success': True,
        'image_url': image_url,
        'message': 'Image uploaded successfully'
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_profile_image(request):
    """Upload home profile image (admin only)"""
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Token '):
        return Response({
            'success': False,
            'error': 'Unauthorized'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token_key = auth_header.split(' ')[1]

    try:
        token = Token.objects.get(key=token_key)
        if not token.user.is_superuser:
            return Response({
                'success': False,
                'error': 'Not authorized'
            }, status=status.HTTP_403_FORBIDDEN)
    except Token.DoesNotExist:
        return Response({
            'success': False,
            'error': 'Invalid token'
        }, status=status.HTTP_401_UNAUTHORIZED)

    if 'image' not in request.FILES:
        return Response({
            'success': False,
            'error': 'No image provided'
        }, status=status.HTTP_400_BAD_REQUEST)

    image = request.FILES['image']
    allowed_extensions = ['.jpg', '.jpeg', '.png']
    file_extension = os.path.splitext(image.name)[1].lower()

    if file_extension not in allowed_extensions:
        return Response({
            'success': False,
            'error': 'Only JPG and PNG files are allowed'
        }, status=status.HTTP_400_BAD_REQUEST)

    profile_path = os.path.join(
        settings.BASE_DIR.parent,
        'frontend',
        'public',
        'assets',
        'profile_pic'
    )
    os.makedirs(profile_path, exist_ok=True)

    filename = f'profile_{uuid.uuid4().hex}{file_extension}'
    fs = FileSystemStorage(location=profile_path)
    saved_filename = fs.save(filename, image)

    image_url = f'/assets/profile_pic/{saved_filename}'

    return Response({
        'success': True,
        'image_url': image_url,
        'message': 'Profile image uploaded successfully'
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_orbit_icon(request):
    """Upload orbit icon (admin only)"""
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Token '):
        return Response({
            'success': False,
            'error': 'Unauthorized'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token_key = auth_header.split(' ')[1]

    try:
        token = Token.objects.get(key=token_key)
        if not token.user.is_superuser:
            return Response({
                'success': False,
                'error': 'Not authorized'
            }, status=status.HTTP_403_FORBIDDEN)
    except Token.DoesNotExist:
        return Response({
            'success': False,
            'error': 'Invalid token'
        }, status=status.HTTP_401_UNAUTHORIZED)

    if 'image' not in request.FILES:
        return Response({
            'success': False,
            'error': 'No image provided'
        }, status=status.HTTP_400_BAD_REQUEST)

    image = request.FILES['image']
    allowed_extensions = ['.jpg', '.jpeg', '.png']
    file_extension = os.path.splitext(image.name)[1].lower()

    if file_extension not in allowed_extensions:
        return Response({
            'success': False,
            'error': 'Only JPG and PNG files are allowed'
        }, status=status.HTTP_400_BAD_REQUEST)

    icons_path = os.path.join(
        settings.BASE_DIR.parent,
        'frontend',
        'public',
        'assets',
        'icons'
    )
    os.makedirs(icons_path, exist_ok=True)

    filename = f'orbit_{uuid.uuid4().hex}{file_extension}'
    fs = FileSystemStorage(location=icons_path)
    saved_filename = fs.save(filename, image)

    image_url = f'/assets/icons/{saved_filename}'

    return Response({
        'success': True,
        'image_url': image_url,
        'message': 'Icon uploaded successfully'
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@parser_classes([MultiPartParser, FormParser])
def upload_resume(request):
    """Upload resume file (PDF, JPG, PNG) - admin only"""
    # Verify admin token
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Token '):
        return Response({
            'success': False,
            'error': 'Unauthorized'
        }, status=status.HTTP_401_UNAUTHORIZED)

    token_key = auth_header.split(' ')[1]

    try:
        token = Token.objects.get(key=token_key)
        if not token.user.is_superuser:
            return Response({
                'success': False,
                'error': 'Not authorized'
            }, status=status.HTTP_403_FORBIDDEN)
    except Token.DoesNotExist:
        return Response({
            'success': False,
            'error': 'Invalid token'
        }, status=status.HTTP_401_UNAUTHORIZED)

    # Handle file upload
    if 'resume' not in request.FILES:
        return Response({
            'success': False,
            'error': 'No resume file provided'
        }, status=status.HTTP_400_BAD_REQUEST)

    resume_file = request.FILES['resume']

    # Validate file type
    allowed_extensions = ['.pdf', '.jpg', '.jpeg', '.png']
    file_extension = os.path.splitext(resume_file.name)[1].lower()

    if file_extension not in allowed_extensions:
        return Response({
            'success': False,
            'error': 'Only PDF, JPG, and PNG files are allowed'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Validate file size (max 10MB)
    if resume_file.size > 10 * 1024 * 1024:
        return Response({
            'success': False,
            'error': 'File size must be less than 10MB'
        }, status=status.HTTP_400_BAD_REQUEST)

    # Save to frontend/public/assets/resume_cv/
    resume_cv_path = os.path.join(
        settings.BASE_DIR.parent,
        'frontend',
        'public',
        'assets',
        'resume_cv'
    )

    # Create directory if it doesn't exist
    os.makedirs(resume_cv_path, exist_ok=True)

    # Generate filename with timestamp to avoid conflicts
    from datetime import datetime
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'resume_{timestamp}{file_extension}'

    # Save file
    fs = FileSystemStorage(location=resume_cv_path)
    saved_filename = fs.save(filename, resume_file)

    # Return URL relative to frontend public folder
    resume_url = f'/assets/resume_cv/{saved_filename}'

    return Response({
        'success': True,
        'resume_url': resume_url,
        'message': 'Resume uploaded successfully'
    }, status=status.HTTP_200_OK)
