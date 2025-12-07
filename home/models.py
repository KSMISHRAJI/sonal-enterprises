from django.db import models
from django.core.validators import RegexValidator

# Phone number validator - exactly 10 digits
phone_regex = RegexValidator(
    regex=r'^\d{10}$',
    message="Phone number must be exactly 10 digits."
)

class ContactInquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(
        max_length=10,  
        validators=[phone_regex],
        help_text="10 digit phone number without country code"
    )
    product_interest = models.CharField(max_length=200, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Inquiry from {self.name}"

class CompanyInfo(models.Model):
    name = models.CharField(max_length=200, default="SONAL ENTERPRISES")
    description = models.TextField(default="Fresh Vegetables, Rice, Indian Spices, Coconut and Coconut products")
    phone = models.CharField(max_length=20, default="+91 883 015 8110")  # UPDATED
    email = models.EmailField(default="info@sonalenterprises.com")
    address = models.TextField(default="House No. 43, Ameya Logistic Park, Uran")
    whatsapp_number = models.CharField(max_length=20, default="918830158110")  # UPDATED (without +)
    
    class Meta:
        verbose_name_plural = "Company Information"
    
    def __str__(self):
        return self.name

# Product Categories
class ProductCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    icon_class = models.CharField(max_length=50, default='fas fa-box')
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Product Categories"
        ordering = ['display_order', 'name']
    
    def __str__(self):
        return self.name

# Products
class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField()
    key_features = models.TextField(help_text="Enter each feature on a new line")
    
    # QUALITY INFO - ALL AS TEXT/CHAR FIELDS
    quality_grade = models.TextField(max_length=100, blank=True, help_text="Premium, Standard, Grade A, etc.")
    shelf_life = models.TextField(max_length=100, blank=True, help_text="6 months, 1 year, etc.")
    
    # PACKAGING & SHIPPING - TEXT FIELDS
    packaging_sizes = models.TextField(max_length=500, blank=True, 
                                       help_text="5kg, 10kg, 20kg, 25kg, 40kg, 50kg (comma separated)")
    container_capacity = models.TextField(max_length=200, blank=True, 
                                          help_text="20ft (20-24 MT) | 40ft (26-28 MT)")
    
    # CERTIFICATIONS & STANDARDS - TEXT FIELD
    certifications = models.TextField(max_length=500, blank=True, 
                                      help_text="HACCP, ISO 22000, SGS, FSSC 22000, etc.")
    
    # FOR VEGETABLES/FRUITS - TEXT FIELDS
    size_grades = models.TextField(max_length=500, blank=True, 
                                   help_text="Small, Medium, Large, Extra Large")
    purity_statement = models.TextField(max_length=500, blank=True, 
                                        default="Free from mold, pests, soil")
    seasonal_availability = models.CharField(max_length=200, blank=True, 
                                             help_text="Jan-Mar, Apr-Jun, Year-round, etc.")
    
    # FLAGS
    is_premium = models.BooleanField(default=False, help_text="Mark as premium product")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    # Images
    image = models.ImageField(upload_to='products/', blank=True)
    image_url = models.URLField(blank=True)
    
    # Display
    display_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['display_order', '-created_at']
    
    def __str__(self):
        return self.name
    
    def get_features_list(self):
        return self.key_features.split('\n') if self.key_features else []
    
    def get_image_url(self):
        if self.image:
            return self.image.url
        return self.image_url or 'https://images.unsplash.com/photo-1542838132-92c53300491e?ixlib=rb-4.0.3&auto=format&fit=crop&w=500&q=80'

# Gallery Images
class GalleryImage(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')
    description = models.TextField(blank=True)
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['display_order']
    
    def __str__(self):
        return self.title