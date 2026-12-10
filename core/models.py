from django.core.validators import FileExtensionValidator
from django.db import models

class JobVacancy(models.Model):
    title = models.CharField(max_length=160)
    department = models.CharField(max_length=120, blank=True)
    location = models.CharField(max_length=120, default="Douala, Cameroon")
    employment_type = models.CharField(max_length=80, blank=True)
    summary = models.CharField(max_length=240)
    description = models.TextField()
    closing_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    posted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-posted_at"]
        verbose_name = "job vacancy"

    def __str__(self):
        return self.title


class InternshipApplication(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    city = models.CharField(max_length=100, blank=True)
    school = models.CharField(max_length=160, blank=True)
    program = models.CharField(max_length=160, blank=True)
    study_level = models.CharField(max_length=80, blank=True)
    area_of_interest = models.CharField(max_length=120)
    start_date = models.DateField(null=True, blank=True)
    duration = models.CharField(max_length=40, blank=True)
    site_availability = models.CharField(max_length=40, blank=True)
    relevant_skills = models.TextField(blank=True)
    safety_certifications = models.TextField(blank=True)
    message = models.TextField()
    cv = models.FileField(
        upload_to="internship/cv/",
        blank=True,
        validators=[FileExtensionValidator(["pdf"])],
    )
    privacy_consent = models.BooleanField(default=False)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.name} — {self.area_of_interest}"


class ProductCategory(models.Model):
    name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=140, unique=True)
    description = models.CharField(max_length=280)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["sort_order", "name"]
        verbose_name_plural = "product categories"

    def __str__(self):
        return self.name


class Product(models.Model):
    class Availability(models.TextChoices):
        ON_REQUEST = "on_request", "Availability on request"
        AVAILABLE = "available", "Available"
        LIMITED = "limited", "Limited availability"
        UNAVAILABLE = "unavailable", "Temporarily unavailable"

    name = models.CharField(max_length=160)
    slug = models.SlugField(max_length=180, unique=True)
    sku = models.CharField(max_length=80, blank=True, db_index=True)
    summary = models.CharField(max_length=280)
    description = models.TextField(blank=True)
    categories = models.ManyToManyField(ProductCategory, related_name="products")
    image = models.FileField(
        upload_to="products/",
        blank=True,
        validators=[FileExtensionValidator(["jpg", "jpeg", "png", "webp"])],
    )
    image_path = models.CharField(max_length=240, blank=True, help_text="Optional existing static image path used when no uploaded image is set.")
    price = models.DecimalField("price (FCFA)", max_digits=12, decimal_places=0, null=True, blank=True, help_text="Enter the amount in FCFA. Pricing-authorized marketing staff can update this value.")
    is_price_indicative = models.BooleanField(default=True, help_text="Mark the displayed amount as a guide price until a pricing-authorized marketer confirms it.")
    availability = models.CharField(max_length=20, choices=Availability.choices, default=Availability.ON_REQUEST)
    is_active = models.BooleanField(default=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["sort_order", "name"]
        permissions = [
            ("change_product_price", "Can change product prices"),
        ]

    def __str__(self):
        return self.name


class ProductEnquiry(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "New"
        REVIEWING = "reviewing", "Reviewing"
        QUOTED = "quoted", "Quote sent"
        CLOSED = "closed", "Closed"

    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name="enquiries")
    name = models.CharField(max_length=120)
    organization = models.CharField(max_length=160, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=40, blank=True)
    quantity = models.PositiveIntegerField(default=1)
    message = models.TextField(blank=True)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.NEW)
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]
        verbose_name = "product enquiry"

    def __str__(self):
        return f"{self.product.name} — {self.name}"
