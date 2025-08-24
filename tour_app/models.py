from django.db import models
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django_countries.fields import CountryField
from decimal import Decimal

def site_logo_upload_path(instance, filename):
    """Upload path for site logo"""
    return f'site_settings/logo/{filename}'

def hero_video_upload_path(instance, filename):
    """Upload path for hero section video"""
    return f'site_settings/hero_video/{filename}'

class SiteSettings(models.Model):
    """Model for managing site-wide settings"""
    
    site_name = models.CharField(
        max_length=100,
        blank=True,
        help_text="Site name to display in navbar"
    )
    
    # Site Branding
    site_logo = models.ImageField(
        upload_to=site_logo_upload_path,
        blank=True,
        null=True,
        help_text="Upload site logo (recommended size: 200x80px)"
    )
    
    # Hero Section
    hero_title = models.CharField(
        max_length=200,
        blank=True,
        help_text="Main title for hero section"
    )
    hero_subtitle = models.TextField(
        blank=True,
        help_text="Subtitle/description for hero section"
    )
    
    hero_video = models.FileField(
        upload_to=hero_video_upload_path,
        blank=True,
        null=True,
        help_text="Upload hero section background video (MP4 format recommended, max 50MB)"
    )
    
    # Contact Information
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
    )
    phone_number = models.CharField(
        validators=[phone_regex],
        max_length=17,
        blank=True,
        help_text="Contact phone number with country code"
    )
    
    whatsapp_number = models.CharField(
        validators=[phone_regex],
        max_length=17,
        blank=True,
        help_text="WhatsApp number with country code"
    )
    
    # Address
    address = models.TextField(
        blank=True,
        help_text="Complete business address"
    )
    
    # Social Media
    instagram_id = models.CharField(
        max_length=100,
        blank=True,
        help_text="Instagram username (without @)"
    )
    
    twitter_account = models.CharField(
        max_length=100,
        blank=True,
        help_text="Twitter/X username (without @)"
    )
    
    facebook_id = models.CharField(
        max_length=100,
        blank=True,
        help_text="Facebook page username or ID"
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(
        default=True,
        help_text="Only one site settings record should be active at a time"
    )
    
    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Site Settings - {self.hero_title or 'Untitled'}"
    
    def save(self, *args, **kwargs):
        """Ensure only one active site settings record exists"""
        if self.is_active:
            SiteSettings.objects.filter(is_active=True).exclude(pk=self.pk).update(is_active=False)
        super().save(*args, **kwargs)
    
    @classmethod
    def get_active_settings(cls):
        """Get the active site settings"""
        return cls.objects.filter(is_active=True).first()


def destination_image_upload_path(instance, filename):
    """Upload path for destination images"""
    return f'destinations/{instance.name.lower().replace(" ", "_")}/{filename}'

class Destination(models.Model):
    """Model for tour destinations"""
    
    name = models.CharField(
        max_length=200,
        help_text="Destination name"
    )
    
    description = models.TextField(
        blank=True,
        help_text="Destination description"
    )
    
    image = models.ImageField(
        upload_to=destination_image_upload_path,
        blank=True,
        null=True,
        help_text="Destination image"
    )
    
    country = CountryField(
        blank=True,
        help_text="Country where destination is located"
    )
    
    is_popular = models.BooleanField(
        default=False,
        help_text="Mark as popular destination"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Destination"
        verbose_name_plural = "Destinations"
        ordering = ['name']
    
    def __str__(self):
        return self.name


def package_image_upload_path(instance, filename):
    """Upload path for tour package images"""
    return f'tour_packages/{instance.name.lower().replace(" ", "_")}/{filename}'

class TourPackage(models.Model):
    """Model for tour packages"""
    
    RATING_CHOICES = [
        (1, '1 Star'),
        (2, '2 Stars'),
        (3, '3 Stars'),
        (4, '4 Stars'),
        (5, '5 Stars'),
    ]
    
    TRANSPORTATION_CHOICES = [
        ('flight', 'Flight'),
        ('bus', 'Bus'),
        ('train', 'Train'),
        ('car', 'Private Car'),
        ('cruise', 'Cruise'),
        ('mixed', 'Mixed Transportation'),
    ]
    
    # Basic Information
    name = models.CharField(
        max_length=200,
        help_text="Tour package name"
    )
    
    total_days = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
        help_text="Total number of tour days"
    )
    
    # Package Images
    image_1 = models.ImageField(
        upload_to=package_image_upload_path,
        blank=True,
        null=True,
        help_text="Primary package image"
    )
    
    image_2 = models.ImageField(
        upload_to=package_image_upload_path,
        blank=True,
        null=True,
        help_text="Secondary package image"
    )
    
    image_3 = models.ImageField(
        upload_to=package_image_upload_path,
        blank=True,
        null=True,
        help_text="Third package image"
    )
    
    # Pricing
    adult_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text="Price per adult"
    )
    
    child_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))],
        help_text="Price per child (2-12 years)"
    )
    
    infant_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.00'))],
        default=0,
        help_text="Price per infant (0-2 years)"
    )
    
    # Destinations
    destinations = models.ManyToManyField(
        Destination,
        blank=True,
        help_text="Destinations included in this package"
    )
    
    # Package Details
    highlights = models.TextField(
        blank=True,
        help_text="Package highlights (one per line or comma separated)"
    )
    
    rooms_segment = models.TextField(
        blank=True,
        help_text="Room accommodation details"
    )
    
    transportation = models.CharField(
        max_length=20,
        choices=TRANSPORTATION_CHOICES,
        default='mixed',
        help_text="Primary mode of transportation"
    )
    
    transportation_details = models.TextField(
        blank=True,
        help_text="Detailed transportation information"
    )
    
    inclusions = models.TextField(
        blank=True,
        help_text="What's included in the package (one per line)"
    )
    
    exclusions = models.TextField(
        blank=True,
        help_text="What's not included in the package (one per line)"
    )
    
    package_highlights = models.TextField(
        blank=True,
        help_text="Special highlights of this package"
    )
    
    rating = models.PositiveIntegerField(
        choices=RATING_CHOICES,
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        help_text="Package rating (1-5 stars)"
    )
    
    # Additional Information
    description = models.TextField(
        blank=True,
        help_text="Detailed package description"
    )
    
    is_featured = models.BooleanField(
        default=False,
        help_text="Mark as featured package"
    )
    
    is_active = models.BooleanField(
        default=True,
        help_text="Package is available for booking"
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Tour Package"
        verbose_name_plural = "Tour Packages"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} ({self.total_days} days)"
    
    def get_destinations_list(self):
        """Get comma-separated list of destinations"""
        return ", ".join([dest.name for dest in self.destinations.all()])
    get_destinations_list.short_description = "Destinations"
    
    def get_rating_display_stars(self):
        """Get rating as stars"""
        return "★" * self.rating + "☆" * (5 - self.rating)
    get_rating_display_stars.short_description = "Rating"
    
    def get_price_range(self):
        """Get price range for display"""
        prices = []
        if self.adult_price is not None:
            prices.append(self.adult_price)
        if self.child_price is not None:
            prices.append(self.child_price)
        if self.infant_price is not None and self.infant_price > 0:
            prices.append(self.infant_price)
        
        if not prices:
            return "Price not set"
        
        min_price = min(prices)
        max_price = max(prices)
        if min_price == max_price:
            return f"{min_price}"
        return f"{min_price} - {max_price}"
    get_price_range.short_description = "Price Range"


def timeline_image_upload_path(instance, filename):
    """Upload path for timeline images"""
    package_name = instance.package.name.lower().replace(" ", "_")
    return f'timeline/{package_name}/day_{instance.day_number or "unknown"}/{filename}'

class PackageTimeline(models.Model):
    """Model for package timeline/itinerary"""
    
    # Required field - package reference
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='timeline_items',
        help_text="Tour package this timeline belongs to"
    )
    
    # Timeline sequence
    day_number = models.PositiveIntegerField(
        blank=True,
        null=True,
        help_text="Day number in the itinerary (optional)"
    )
    
    # Location Information
    starting_location = models.CharField(
        max_length=200,
        blank=True,
        help_text="Starting location for this day/segment"
    )
    
    destination = models.CharField(
        max_length=200,
        blank=True,
        help_text="Destination for this day/segment"
    )
    
    next_location = models.CharField(
        max_length=200,
        blank=True,
        help_text="Next location to visit"
    )
    
    # Timeline Details
    total_days = models.PositiveIntegerField(
        blank=True,
        null=True,
        validators=[MinValueValidator(1)],
        help_text="Number of days for this segment (optional)"
    )
    
    activities = models.TextField(
        blank=True,
        help_text="Activities planned for this day/segment"
    )
    
    # Timeline Images
    image_1 = models.ImageField(
        upload_to=timeline_image_upload_path,
        blank=True,
        null=True,
        help_text="Primary image for this timeline item"
    )
    
    image_2 = models.ImageField(
        upload_to=timeline_image_upload_path,
        blank=True,
        null=True,
        help_text="Secondary image for this timeline item"
    )
    
    image_3 = models.ImageField(
        upload_to=timeline_image_upload_path,
        blank=True,
        null=True,
        help_text="Third image for this timeline item"
    )
    
    # Additional Information
    description = models.TextField(
        blank=True,
        help_text="Detailed description of this timeline item"
    )
    
    notes = models.TextField(
        blank=True,
        help_text="Special notes or instructions for this day"
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Package Timeline"
        verbose_name_plural = "Package Timelines"
        ordering = ['package', 'day_number', 'created_at']
        unique_together = ['package', 'day_number']
    
    def __str__(self):
        if self.day_number:
            return f"{self.package.name} - Day {self.day_number}"
        return f"{self.package.name} - Timeline Item"
    
    def get_location_summary(self):
        """Get summary of locations for this timeline item"""
        locations = []
        if self.starting_location:
            locations.append(f"From: {self.starting_location}")
        if self.destination:
            locations.append(f"To: {self.destination}")
        if self.next_location:
            locations.append(f"Next: {self.next_location}")
        return " | ".join(locations) if locations else "No locations specified"
    get_location_summary.short_description = "Locations"
    
    def has_images(self):
        """Check if timeline item has any images"""
        return bool(self.image_1 or self.image_2 or self.image_3)
    has_images.boolean = True
    has_images.short_description = "Has Images"


class ContactEnquiry(models.Model):
    """Model for customer contact enquiries"""
    
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('responded', 'Responded'),
        ('closed', 'Closed'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ]
    
    # Customer Information
    customer_name = models.CharField(
        max_length=200,
        help_text="Customer's full name"
    )
    
    email = models.EmailField(
        help_text="Customer's email address"
    )
    
    phone_regex = RegexValidator(
        regex=r'^\+?1?\d{9,15}$',
        message="Phone number must be entered in the format: '+999999999'. Up to 15 digits allowed."
    )
    phone_number = models.CharField(
        validators=[phone_regex],
        max_length=17,
        help_text="Phone number with country code (e.g., +1234567890)"
    )
    
    country = CountryField(
        blank=True,
        help_text="Customer's country"
    )
    
    # Enquiry Details
    subject = models.CharField(
        max_length=200,
        blank=True,
        help_text="Enquiry subject (optional)"
    )
    
    message = models.TextField(
        help_text="Customer's message or enquiry"
    )
    
    # Package Interest (Optional)
    interested_package = models.ForeignKey(
        TourPackage,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        help_text="Package customer is interested in (if any)"
    )
    
    # Travel Details (Optional)
    travel_date = models.DateField(
        blank=True,
        null=True,
        help_text="Preferred travel date"
    )
    
    number_of_travelers = models.PositiveIntegerField(
        blank=True,
        null=True,
        validators=[MinValueValidator(1)],
        help_text="Number of travelers"
    )
    
    # Enquiry Management
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new',
        help_text="Current status of the enquiry"
    )
    
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default='medium',
        help_text="Priority level of the enquiry"
    )
    
    # Admin Notes
    admin_notes = models.TextField(
        blank=True,
        help_text="Internal notes for admin use"
    )
    
    assigned_to = models.ForeignKey(
        'auth.User',
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        help_text="Staff member assigned to handle this enquiry"
    )
    
    # Response Details
    response_sent = models.BooleanField(
        default=False,
        help_text="Has a response been sent to the customer?"
    )
    
    response_date = models.DateTimeField(
        blank=True,
        null=True,
        help_text="Date when response was sent"
    )
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Contact Enquiry"
        verbose_name_plural = "Contact Enquiries"
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.customer_name} - {self.subject or 'General Enquiry'}"
    
    def get_status_color(self):
        """Get color for status display"""
        colors = {
            'new': '#dc3545',      # Red
            'in_progress': '#ffc107',  # Yellow
            'responded': '#28a745',    # Green
            'closed': '#6c757d',       # Gray
        }
        return colors.get(self.status, '#6c757d')
    
    def get_priority_color(self):
        """Get color for priority display"""
        colors = {
            'low': '#28a745',      # Green
            'medium': '#ffc107',   # Yellow
            'high': '#fd7e14',     # Orange
            'urgent': '#dc3545',   # Red
        }
        return colors.get(self.priority, '#6c757d')
    
    def is_overdue(self):
        """Check if enquiry is overdue (more than 2 days old and not responded)"""
        from django.utils import timezone
        from datetime import timedelta
        
        if self.response_sent:
            return False
        
        overdue_date = timezone.now() - timedelta(days=2)
        return self.created_at < overdue_date
    is_overdue.boolean = True
    is_overdue.short_description = "Overdue"
    
    def days_since_enquiry(self):
        """Get number of days since enquiry was created"""
        from django.utils import timezone
        
        delta = timezone.now() - self.created_at
        return delta.days
    days_since_enquiry.short_description = "Days Old"
