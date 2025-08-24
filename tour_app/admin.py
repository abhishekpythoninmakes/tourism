from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.utils import timezone
from .models import SiteSettings, Destination, TourPackage, PackageTimeline, ContactEnquiry

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """Admin configuration for Site Settings"""
    
    list_display = [
        'hero_title', 
        'phone_number', 
        'whatsapp_number', 
        'is_active', 
        'logo_preview',
        'updated_at'
    ]
    
    list_filter = ['is_active', 'created_at', 'updated_at']
    
    search_fields = ['hero_title', 'hero_subtitle', 'phone_number', 'address']
    
    readonly_fields = ['created_at', 'updated_at', 'logo_preview', 'hero_video_preview']
    
    fieldsets = (
        ('Site Branding', {
            'fields': ('site_logo', 'logo_preview'),
            'classes': ('wide',),
        }),
        ('Hero Section', {
            'fields': ('hero_title', 'hero_subtitle', 'hero_video', 'hero_video_preview'),
            'classes': ('wide',),
        }),
        ('Contact Information', {
            'fields': ('phone_number', 'whatsapp_number', 'address'),
            'classes': ('wide',),
        }),
        ('Social Media', {
            'fields': ('instagram_id', 'twitter_account', 'facebook_id'),
            'classes': ('wide',),
        }),
        ('Settings', {
            'fields': ('is_active',),
            'classes': ('wide',),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
    
    def logo_preview(self, obj):
        """Display logo preview in admin"""
        if obj.site_logo:
            return format_html(
                '<img src="{}" style="max-height: 100px; max-width: 200px;" />',
                obj.site_logo.url
            )
        return "No logo uploaded"
    logo_preview.short_description = "Logo Preview"
    
    def hero_video_preview(self, obj):
        """Display hero video preview in admin"""
        if obj.hero_video:
            return format_html(
                '<video controls style="max-height: 200px; max-width: 300px;">'
                '<source src="{}" type="video/mp4">'
                'Your browser does not support the video tag.'
                '</video>',
                obj.hero_video.url
            )
        return "No video uploaded"
    hero_video_preview.short_description = "Hero Video Preview"
    
    def has_add_permission(self, request):
        """Limit to one site settings record"""
        if SiteSettings.objects.exists():
            return False
        return super().has_add_permission(request)
    
    def get_actions(self, request):
        """Remove delete action to prevent accidental deletion"""
        actions = super().get_actions(request)
        if 'delete_selected' in actions:
            del actions['delete_selected']
        return actions


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    """Admin configuration for Destinations"""
    
    list_display = [
        'name', 
        'country', 
        'is_popular', 
        'image_preview',
        'created_at'
    ]
    
    list_filter = ['is_popular', 'country', 'created_at']
    
    search_fields = ['name', 'description']
    
    readonly_fields = ['created_at', 'updated_at', 'image_preview']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'description', 'country', 'is_popular'),
            'classes': ('wide',),
        }),
        ('Image', {
            'fields': ('image', 'image_preview'),
            'classes': ('wide',),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
    
    def image_preview(self, obj):
        """Display image preview in admin"""
        if obj.image:
            return format_html(
                '<img src="{}" style="max-height: 100px; max-width: 150px;" />',
                obj.image.url
            )
        return "No image uploaded"
    image_preview.short_description = "Image Preview"
    
    list_editable = ['is_popular']
    
    actions = ['mark_as_popular', 'mark_as_not_popular']
    
    def mark_as_popular(self, request, queryset):
        """Mark selected destinations as popular"""
        updated = queryset.update(is_popular=True)
        self.message_user(request, f'{updated} destinations marked as popular.')
    mark_as_popular.short_description = "Mark selected destinations as popular"
    
    def mark_as_not_popular(self, request, queryset):
        """Mark selected destinations as not popular"""
        updated = queryset.update(is_popular=False)
        self.message_user(request, f'{updated} destinations marked as not popular.')
    mark_as_not_popular.short_description = "Mark selected destinations as not popular"


class PackageTimelineInline(admin.TabularInline):
    """Inline admin for Package Timeline items"""
    model = PackageTimeline
    extra = 1
    fields = ['day_number', 'starting_location', 'destination', 'next_location', 'activities', 'total_days']
    ordering = ['day_number']


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    """Admin configuration for Tour Packages"""
    
    list_display = [
        'name',
        'total_days',
        'get_price_range',
        'rating',  # Added raw rating field for list_editable
        'get_rating_display_stars',
        'is_featured',
        'is_active',
        'image_1_preview',
        'get_destinations_list',
        'created_at'
    ]
    
    list_filter = [
        'is_featured',
        'is_active',
        'rating',
        'transportation',
        'total_days',
        'destinations',
        'created_at'
    ]
    
    search_fields = [
        'name',
        'description',
        'highlights',
        'destinations__name'
    ]
    
    readonly_fields = [
        'created_at',
        'updated_at',
        'image_1_preview',
        'image_2_preview',
        'image_3_preview',
        'get_price_range',
        'get_rating_display_stars'
    ]
    
    filter_horizontal = ['destinations']
    
    list_editable = ['is_featured', 'is_active', 'rating']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'total_days', 'description', 'is_featured', 'is_active'),
            'classes': ('wide',),
        }),
        ('Package Images', {
            'fields': (
                ('image_1', 'image_1_preview'),
                ('image_2', 'image_2_preview'),
                ('image_3', 'image_3_preview')
            ),
            'classes': ('wide',),
        }),
        ('Pricing', {
            'fields': ('adult_price', 'child_price', 'infant_price', 'get_price_range'),
            'classes': ('wide',),
        }),
        ('Destinations', {
            'fields': ('destinations',),
            'classes': ('wide',),
        }),
        ('Package Details', {
            'fields': (
                'highlights',
                'package_highlights',
                'rooms_segment',
                ('transportation', 'transportation_details'),
                'inclusions',
                'exclusions'
            ),
            'classes': ('wide',),
        }),
        ('Rating & Review', {
            'fields': ('rating', 'get_rating_display_stars'),
            'classes': ('wide',),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
    
    def image_1_preview(self, obj):
        """Display image 1 preview in admin"""
        if obj.image_1:
            return format_html(
                '<img src="{}" style="max-height: 100px; max-width: 150px;" />',
                obj.image_1.url
            )
        return "No image uploaded"
    image_1_preview.short_description = "Image 1 Preview"
    
    def image_2_preview(self, obj):
        """Display image 2 preview in admin"""
        if obj.image_2:
            return format_html(
                '<img src="{}" style="max-height: 100px; max-width: 150px;" />',
                obj.image_2.url
            )
        return "No image uploaded"
    image_2_preview.short_description = "Image 2 Preview"
    
    def image_3_preview(self, obj):
        """Display image 3 preview in admin"""
        if obj.image_3:
            return format_html(
                '<img src="{}" style="max-height: 100px; max-width: 150px;" />',
                obj.image_3.url
            )
        return "No image uploaded"
    image_3_preview.short_description = "Image 3 Preview"
    
    actions = ['mark_as_featured', 'mark_as_not_featured', 'activate_packages', 'deactivate_packages']
    
    def mark_as_featured(self, request, queryset):
        """Mark selected packages as featured"""
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'{updated} packages marked as featured.')
    mark_as_featured.short_description = "Mark selected packages as featured"
    
    def mark_as_not_featured(self, request, queryset):
        """Mark selected packages as not featured"""
        updated = queryset.update(is_featured=False)
        self.message_user(request, f'{updated} packages marked as not featured.')
    mark_as_not_featured.short_description = "Mark selected packages as not featured"
    
    def activate_packages(self, request, queryset):
        """Activate selected packages"""
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} packages activated.')
    activate_packages.short_description = "Activate selected packages"
    
    def deactivate_packages(self, request, queryset):
        """Deactivate selected packages"""
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} packages deactivated.')
    deactivate_packages.short_description = "Deactivate selected packages"
    
    def get_queryset(self, request):
        """Optimize queryset with prefetch_related for destinations"""
        return super().get_queryset(request).prefetch_related('destinations')
    
    inlines = [PackageTimelineInline]


@admin.register(PackageTimeline)
class PackageTimelineAdmin(admin.ModelAdmin):
    """Admin configuration for Package Timeline"""
    
    list_display = [
        'package',
        'day_number',
        'starting_location',
        'destination',
        'next_location',
        'total_days',
        'has_images',
        'image_1_preview',
        'created_at'
    ]
    
    list_filter = [
        'package',
        'day_number',
        'total_days',
        'created_at'
    ]
    
    search_fields = [
        'package__name',
        'starting_location',
        'destination',
        'next_location',
        'activities',
        'description'
    ]
    
    readonly_fields = [
        'created_at',
        'updated_at',
        'image_1_preview',
        'image_2_preview',
        'image_3_preview',
        'get_location_summary'
    ]
    
    list_editable = ['day_number']
    
    fieldsets = (
        ('Package Information', {
            'fields': ('package',),
            'classes': ('wide',),
        }),
        ('Timeline Details', {
            'fields': ('day_number', 'total_days', 'get_location_summary'),
            'classes': ('wide',),
        }),
        ('Locations', {
            'fields': ('starting_location', 'destination', 'next_location'),
            'classes': ('wide',),
        }),
        ('Activities & Description', {
            'fields': ('activities', 'description', 'notes'),
            'classes': ('wide',),
        }),
        ('Timeline Images', {
            'fields': (
                ('image_1', 'image_1_preview'),
                ('image_2', 'image_2_preview'),
                ('image_3', 'image_3_preview')
            ),
            'classes': ('wide',),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
    
    def image_1_preview(self, obj):
        """Display image 1 preview in admin"""
        if obj.image_1:
            return format_html(
                '<img src="{}" style="max-height: 80px; max-width: 120px;" />',
                obj.image_1.url
            )
        return "No image"
    image_1_preview.short_description = "Image 1"
    
    def image_2_preview(self, obj):
        """Display image 2 preview in admin"""
        if obj.image_2:
            return format_html(
                '<img src="{}" style="max-height: 80px; max-width: 120px;" />',
                obj.image_2.url
            )
        return "No image"
    image_2_preview.short_description = "Image 2"
    
    def image_3_preview(self, obj):
        """Display image 3 preview in admin"""
        if obj.image_3:
            return format_html(
                '<img src="{}" style="max-height: 80px; max-width: 120px;" />',
                obj.image_3.url
            )
        return "No image"
    image_3_preview.short_description = "Image 3"
    
    actions = ['duplicate_timeline_item']
    
    def duplicate_timeline_item(self, request, queryset):
        """Duplicate selected timeline items"""
        duplicated = 0
        for timeline_item in queryset:
            timeline_item.pk = None
            timeline_item.day_number = None  # Reset day number for manual assignment
            timeline_item.save()
            duplicated += 1
        self.message_user(request, f'{duplicated} timeline items duplicated.')
    duplicate_timeline_item.short_description = "Duplicate selected timeline items"
    
    def get_queryset(self, request):
        """Optimize queryset with select_related for package"""
        return super().get_queryset(request).select_related('package')


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    """Admin configuration for Contact Enquiries"""
    
    list_display = [
        'customer_name',
        'email',
        'phone_number',
        'subject',
        'status',  # Added raw status field for list_editable
        'status_colored',
        'priority',  # Added raw priority field for list_editable
        'priority_colored',
        'interested_package',
        'response_sent',
        'is_overdue',
        'days_since_enquiry',
        'assigned_to',
        'created_at'
    ]
    
    list_filter = [
        'status',
        'priority',
        'response_sent',
        'country',
        'interested_package',
        'assigned_to',
        'travel_date',
        'created_at',
        'updated_at'
    ]
    
    search_fields = [
        'customer_name',
        'email',
        'phone_number',
        'subject',
        'message',
        'interested_package__name'
    ]
    
    readonly_fields = [
        'created_at',
        'updated_at',
        'days_since_enquiry',
        'is_overdue'
    ]
    
    list_editable = [
        'status',
        'priority',
        'assigned_to',
        'response_sent'
    ]
    
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Customer Information', {
            'fields': ('customer_name', 'email', 'phone_number', 'country'),
            'classes': ('wide',),
        }),
        ('Enquiry Details', {
            'fields': ('subject', 'message', 'interested_package'),
            'classes': ('wide',),
        }),
        ('Travel Information', {
            'fields': ('travel_date', 'number_of_travelers'),
            'classes': ('wide',),
        }),
        ('Enquiry Management', {
            'fields': ('status', 'priority', 'assigned_to'),
            'classes': ('wide',),
        }),
        ('Response Details', {
            'fields': ('response_sent', 'response_date', 'admin_notes'),
            'classes': ('wide',),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'days_since_enquiry', 'is_overdue'),
            'classes': ('collapse',),
        }),
    )
    
    def status_colored(self, obj):
        """Display status with color coding"""
        color = obj.get_status_color()
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_colored.short_description = "Status"
    status_colored.admin_order_field = 'status'
    
    def priority_colored(self, obj):
        """Display priority with color coding"""
        color = obj.get_priority_color()
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color,
            obj.get_priority_display()
        )
    priority_colored.short_description = "Priority"
    priority_colored.admin_order_field = 'priority'
    
    actions = [
        'mark_as_new',
        'mark_as_in_progress',
        'mark_as_responded',
        'mark_as_closed',
        'mark_response_sent',
        'assign_to_me'
    ]
    
    def mark_as_new(self, request, queryset):
        """Mark selected enquiries as new"""
        updated = queryset.update(status='new')
        self.message_user(request, f'{updated} enquiries marked as new.')
    mark_as_new.short_description = "Mark selected enquiries as new"
    
    def mark_as_in_progress(self, request, queryset):
        """Mark selected enquiries as in progress"""
        updated = queryset.update(status='in_progress')
        self.message_user(request, f'{updated} enquiries marked as in progress.')
    mark_as_in_progress.short_description = "Mark selected enquiries as in progress"
    
    def mark_as_responded(self, request, queryset):
        """Mark selected enquiries as responded"""
        updated = queryset.update(status='responded', response_sent=True, response_date=timezone.now())
        self.message_user(request, f'{updated} enquiries marked as responded.')
    mark_as_responded.short_description = "Mark selected enquiries as responded"
    
    def mark_as_closed(self, request, queryset):
        """Mark selected enquiries as closed"""
        updated = queryset.update(status='closed')
        self.message_user(request, f'{updated} enquiries marked as closed.')
    mark_as_closed.short_description = "Mark selected enquiries as closed"
    
    def mark_response_sent(self, request, queryset):
        """Mark response as sent for selected enquiries"""
        updated = queryset.update(response_sent=True, response_date=timezone.now())
        self.message_user(request, f'Response marked as sent for {updated} enquiries.')
    mark_response_sent.short_description = "Mark response as sent"
    
    def assign_to_me(self, request, queryset):
        """Assign selected enquiries to current user"""
        updated = queryset.update(assigned_to=request.user)
        self.message_user(request, f'{updated} enquiries assigned to you.')
    assign_to_me.short_description = "Assign selected enquiries to me"
    
    def get_queryset(self, request):
        """Optimize queryset with select_related"""
        return super().get_queryset(request).select_related(
            'interested_package',
            'assigned_to'
        )
    
    def save_model(self, request, obj, form, change):
        """Auto-set response_date when response_sent is marked as True"""
        if obj.response_sent and not obj.response_date:
            obj.response_date = timezone.now()
        super().save_model(request, obj, form, change)
