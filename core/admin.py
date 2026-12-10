from django.contrib import admin
from .models import InternshipApplication, JobVacancy, Product, ProductCategory, ProductEnquiry


@admin.register(JobVacancy)
class JobVacancyAdmin(admin.ModelAdmin):
    list_display = ("title", "department", "location", "employment_type", "closing_date", "is_active")
    list_filter = ("is_active", "employment_type", "location")
    search_fields = ("title", "department", "summary", "description")
    list_editable = ("is_active",)
    date_hierarchy = "posted_at"
    readonly_fields = ("posted_at",)
    fieldsets = (
        ("Vacancy details", {"fields": ("title", "department", "location", "employment_type", "summary", "description", "closing_date")}),
        ("Public listing", {"fields": ("is_active", "posted_at"), "description": "Turn off the listing to remove it from the public vacancies page, or delete it when it is no longer needed."}),
    )

admin.site.site_header = "IES Staff Workspace"
admin.site.site_title = "IES Staff Workspace"
admin.site.index_title = "Manage products, vacancies, and applications"


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "sort_order", "is_active")
    list_editable = ("sort_order", "is_active")
    search_fields = ("name", "description")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "sku", "availability", "price", "is_price_indicative", "is_active", "sort_order")
    list_filter = ("categories", "availability", "is_active")
    list_editable = ("availability", "is_active", "sort_order")
    search_fields = ("name", "sku", "summary", "description")
    filter_horizontal = ("categories",)
    prepopulated_fields = {"slug": ("name",)}
    readonly_fields = ("created_at", "updated_at")
    fieldsets = (
        ("Product information", {"fields": ("name", "slug", "sku", "summary", "description", "categories")}),
        ("Image and pricing", {"fields": ("image", "image_path", "price", "is_price_indicative", "availability")}),
        ("Store listing", {"fields": ("is_active", "sort_order", "created_at", "updated_at")}),
    )

    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)
        if request.user.has_perm("core.change_product_price"):
            return fieldsets
        return (
            fieldsets[0],
            ("Image and pricing", {
                "fields": ("image", "image_path", "price", "is_price_indicative", "availability"),
                "description": "Price is locked. Only a designated Product Pricing Authority can set or change it.",
            }),
            *fieldsets[2:],
        )

    def get_readonly_fields(self, request, obj=None):
        readonly = list(super().get_readonly_fields(request, obj))
        if not request.user.has_perm("core.change_product_price"):
            readonly.extend(("price", "is_price_indicative"))
        return tuple(readonly)


@admin.register(ProductEnquiry)
class ProductEnquiryAdmin(admin.ModelAdmin):
    list_display = ("product", "name", "organization", "email", "quantity", "status", "submitted_at")
    list_filter = ("status", "submitted_at", "product__categories")
    list_editable = ("status",)
    search_fields = ("product__name", "name", "organization", "email", "phone")
    readonly_fields = ("product", "name", "organization", "email", "phone", "quantity", "message", "submitted_at")
    date_hierarchy = "submitted_at"


@admin.register(InternshipApplication)
class InternshipApplicationAdmin(admin.ModelAdmin):
    list_display = ("name", "area_of_interest", "study_level", "email", "submitted_at")
    list_filter = ("area_of_interest", "submitted_at")
    search_fields = ("name", "email", "school", "program", "area_of_interest")
    readonly_fields = ("submitted_at",)
