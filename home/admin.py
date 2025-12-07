from django.contrib import admin
from .models import CompanyInfo, ProductCategory, Product, ContactInquiry, GalleryImage
from django.utils.html import format_html

@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'phone']
    def has_add_permission(self, request):
        return False if self.model.objects.count() > 0 else super().has_add_permission(request)

@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon_class', 'display_order', 'is_active']
    list_editable = ['display_order', 'is_active']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'quality_grade', 'is_premium', 'is_featured', 'preview_image']
    list_filter = ['category', 'is_premium', 'is_featured', 'is_active']
    search_fields = ['name', 'description']
    list_editable = ['is_premium', 'is_featured']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'name', 'description', 'key_features')
        }),
        ('Quality Specifications', {
            'fields': ('quality_grade', 'shelf_life', 'size_grades', 'purity_statement', 'seasonal_availability')
        }),
        ('Export Details', {
            'fields': ('packaging_sizes', 'container_capacity', 'certifications')
        }),
        ('Status Flags', {
            'fields': ('is_premium', 'is_featured', 'is_active', 'display_order')
        }),
        ('Images', {
            'fields': ('image', 'image_url')
        }),
    )
    
    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />', obj.image.url)
        elif obj.image_url:
            return format_html('<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 5px;" />', obj.image_url)
        return "No image"
    preview_image.short_description = 'Image'

@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'product_interest', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    readonly_fields = ['created_at']

@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ['title', 'image_preview', 'display_order', 'is_active']
    list_editable = ['display_order', 'is_active']
    
    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" />', obj.image.url)
        return "-"
    image_preview.short_description = 'Preview'