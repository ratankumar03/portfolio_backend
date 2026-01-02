from rest_framework import viewsets, status
from rest_framework.decorators import api_view, action
from rest_framework.response import Response
from .models import ContactMessage, VisitorLog
from .serializers import ContactMessageSerializer, VisitorLogSerializer
from .mongodb import mongodb
from django.core.mail import send_mail
from django.conf import settings
from bson import ObjectId
import json


class ContactMessageViewSet(viewsets.ModelViewSet):
    """ViewSet for contact messages"""
    queryset = ContactMessage.objects.all()
    serializer_class = ContactMessageSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Thank you for your message! I will get back to you soon.',
                'data': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_portfolio_data(request):
    """API endpoint to get all portfolio data from MongoDB"""
    try:
        # Get MongoDB collection
        portfolio_collection = mongodb.get_collection('portfolio')

        # Fetch the portfolio document
        portfolio_doc = portfolio_collection.find_one()

        if portfolio_doc:
            # Remove MongoDB's _id field as it's not JSON serializable
            portfolio_doc.pop('_id', None)
            return Response(portfolio_doc, status=status.HTTP_200_OK)
        else:
            # Return fallback hardcoded data if MongoDB is empty
            return Response({
                'message': 'No portfolio data found in database. Please run: python manage.py seed_mongodb',
                'personal_info': {
                    'name': 'Ratan Kumar Majhi',
                    'title': 'Python & Django Developer | ML Enthusiast',
                    'email': 'ratanmajhi1203@gmail.com',
                    'phone': '+91-7477431203',
                },
                'skills': {'technical': [], 'tools': [], 'concepts': []},
                'experience': [],
                'projects': {'personal': [], 'group': []},
                'education': [],
                'certifications': [],
                'achievements': []
            }, status=status.HTTP_200_OK)

    except Exception as e:
        return Response({
            'error': f'Error fetching portfolio data: {str(e)}',
            'message': 'Please check MongoDB connection and run: python manage.py seed_mongodb'
        }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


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
