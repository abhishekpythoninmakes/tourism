from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.db.models import Q
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import SiteSettings, TourPackage, PackageTimeline, ContactEnquiry

def index(request):
    site_settings = SiteSettings.objects.first()
    packages = TourPackage.objects.filter(is_active=True).order_by('-created_at')
    
    # Handle search and filter
    search_query = request.GET.get('search', '')
    filter_days = request.GET.get('days', '')
    filter_rating = request.GET.get('rating', '')
    
    if search_query:
        packages = packages.filter(
            Q(name__icontains=search_query) |
            Q(destinations__name__icontains=search_query) |
            Q(highlights__icontains=search_query)
        ).distinct()
    
    if filter_days:
        packages = packages.filter(total_days=filter_days)
    
    if filter_rating:
        packages = packages.filter(rating__gte=filter_rating)
    
    context = {
        'site_settings': site_settings,
        'packages': packages,
        'search_query': search_query,
        'filter_days': filter_days,
        'filter_rating': filter_rating,
    }
    return render(request, 'tour_app/index.html', context)

def package_detail(request, package_id):
    package = get_object_or_404(TourPackage, id=package_id, is_active=True)
    site_settings = SiteSettings.objects.first()
    timeline = PackageTimeline.objects.filter(package=package).order_by('id')
    
    context = {
        'package': package,
        'site_settings': site_settings,
        'timeline': timeline,
    }
    return render(request, 'tour_app/package_detail.html', context)

def whatsapp_redirect(request, package_id):
    package = get_object_or_404(TourPackage, id=package_id)
    site_settings = SiteSettings.objects.first()
    
    if site_settings and site_settings.whatsapp_number:
        whatsapp_number = site_settings.whatsapp_number.replace('+', '').replace(' ', '')
        message = f"Hi! I'm interested in the {package.name} tour package. Could you please provide more details and pricing information?"
        whatsapp_url = f"https://wa.me/{whatsapp_number}?text={message}"
        return redirect(whatsapp_url)
    
    messages.error(request, "WhatsApp contact not available.")
    return redirect('package_detail', package_id=package_id)

@csrf_exempt
def contact_form_submit(request):
    if request.method == 'POST':
        try:
            if request.content_type == 'application/json':
                data = json.loads(request.body)
            else:
                data = request.POST
            
            contact_enquiry = ContactEnquiry.objects.create(
                customer_name=data.get('name'),
                email=data.get('email'),
                phone_number=data.get('phone_number'),
                message=data.get('message')
            )
            return JsonResponse({'success': True, 'message': 'Thank you for contacting us! We will get back to you soon.'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': f'Error: {str(e)}'})
    
    return JsonResponse({'success': False, 'message': 'Invalid request method.'})

def search_packages(request):
    query = request.GET.get('search', '')
    packages = TourPackage.objects.filter(is_active=True)
    
    if query and len(query.strip()) >= 2:
        packages = packages.filter(
            Q(name__icontains=query) |
            Q(destinations__name__icontains=query) |
            Q(highlights__icontains=query)
        ).distinct()[:6]  # Limit to 6 results
    else:
        packages = []
    
    if request.headers.get('HX-Request'):
        return render(request, 'tour_app/search_results.html', {'packages': packages, 'query': query})
    
    # Fallback for non-HTMX requests
    packages_data = []
    for package in packages:
        image_url = ''
        if package.image_1:
            image_url = package.image_1.url
        elif package.image_2:
            image_url = package.image_2.url
        elif package.image_3:
            image_url = package.image_3.url
            
        packages_data.append({
            'id': package.id,
            'name': package.name,
            'image': image_url,
            'price_range': package.get_price_range(),
            'rating': package.rating,
            'total_days': package.total_days,
        })
    
    return JsonResponse({'packages': packages_data})
