from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.db.models import Count, Q
from django.http import Http404
from django.utils import timezone
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.utils.dateparse import parse_date
from .models import InternshipApplication, JobVacancy, Product, ProductCategory, ProductEnquiry

# Create your views here.
def home(request):
    return render(request, "core/home.html")


def service_detail(request, service_slug):
    services = {
        "blasting-painting": {
            "number": "01",
            "title": "Blasting & painting",
            "image": "core/images/ies-blasting-painting.png",
            "image_alt": "Industrial worker abrasive blasting a steel structure to prepare it for painting",
            "intro": "IES provides abrasive blasting and industrial painting to prepare steel surfaces and apply protective coating systems.",
            "overview": "Each blasting and painting scope is planned around the surface condition, project specification, operating environment, and site requirements.",
            "capabilities": [
                "Abrasive blasting and surface preparation",
                "Removal of rust and surface contaminants",
                "Industrial painting and coating application",
                "Coating-system coordination to project specifications",
            ],
            "gallery_eyebrow": "Blasting & painting in practice",
            "gallery_title": "Surface preparation and protective coating work",
            "gallery_intro": "These IES project photographs show surface preparation and protective coating work on industrial floors, pipework, fittings, and steel structures.",
            "gallery_layout": "paintwork",
            "gallery": [
                {"image": "core/images/services/blasting-painting/blasting-painting-project-01.jpg", "alt": "Technician in protective coveralls applying a spray coating to an industrial floor", "caption": "Spray coating application on an industrial floor"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-02.jpg", "alt": "Coated industrial pipe sections laid out outdoors for inspection", "caption": "Protective coating on prepared pipe spools"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-03.jpg", "alt": "Technicians preparing industrial pipework at an outdoor worksite", "caption": "Pipework preparation at site"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-04.jpg", "alt": "Technician applying a coating to industrial pipe assemblies", "caption": "Applying coating to pipe assemblies"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-05.jpg", "alt": "Close view of a protective coating applied to a pipe and flange", "caption": "Coating around pipe joints and flanges"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-06.jpg", "alt": "Painted pipe spools staged outdoors for inspection", "caption": "Coated pipes prepared for inspection"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-07.jpg", "alt": "Industrial pipe spools with a finished protective coating", "caption": "Finished coating on project pipework"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-08.jpg", "alt": "Technician pressure-cleaning pipework before surface treatment", "caption": "Pressure cleaning before surface treatment"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-09.jpg", "alt": "Newly coated industrial pipe fittings ready for handling", "caption": "Protective finish on steel fittings"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-10.jpg", "alt": "Technician applying paint to industrial pipework at an outdoor site", "caption": "Field painting on industrial pipework"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-11.jpg", "alt": "IES technician coating pipe sections in a work area", "caption": "Coating application on pipe sections"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-12.jpg", "alt": "Technician applying a coating along a long industrial pipe", "caption": "Coating application along a pipe assembly"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-13.jpg", "alt": "Worker applying a protective coating to a steel surface outdoors", "caption": "Protective coating at the worksite"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-14.jpg", "alt": "Technician spray-painting a blue industrial steel enclosure", "caption": "Spray painting an industrial enclosure"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-15.jpg", "alt": "Technician pressure-washing an enclosed industrial floor", "caption": "Cleaning an enclosed surface before coating"},
                {"image": "core/images/services/blasting-painting/blasting-painting-project-16.jpg", "alt": "Technician carrying out high-pressure surface preparation in an enclosed work area", "caption": "Surface preparation in an enclosed work area"},
            ],
            "approach": "Our team coordinates the preparation and coating scope with client specifications, site conditions, safety controls, and the required finish.",
        },
        "thermal-insulation": {
            "number": "05",
            "title": "Thermal insulation",
            "image": "core/images/services/thermal-insulation/thermal-insulation-team-installation.jpg",
            "image_alt": "IES technicians installing metal jacketing around industrial pipework",
            "image_layout": "portrait",
            "intro": "IES provides thermal insulation and protective metal jacketing for industrial pipework and equipment, with work planned around each asset and site requirement.",
            "overview": "Thermal insulation helps manage heat transfer on process lines and equipment. A well-fitted insulation system can support operating efficiency, help protect workers from hot surfaces, and shield insulation materials from site exposure.",
            "capabilities": [
                "Insulation for industrial pipes and process equipment",
                "Insulation detailing around valves, bends, and fittings",
                "Protective metal cladding and jacketing",
                "Installation and maintenance coordination at site",
            ],
            "quick_facts": [
                {"label": "Typical assets", "value": "Process pipes, valves, fittings, and equipment"},
                {"label": "System components", "value": "Thermal insulation with protective outer jacketing"},
                {"label": "Planning focus", "value": "Operating conditions, asset geometry, access, and project specification"},
            ],
            "approach": "IES coordinates the insulation scope with the client’s technical requirements and site conditions. The asset, operating temperature, exposure, access needs, and maintenance requirements inform material selection, detailing, installation, and the protective finish.",
            "gallery_eyebrow": "Thermal insulation in practice",
            "gallery_title": "Insulation and cladding on industrial assets",
            "gallery_intro": "IES project photographs show technicians fitting protective jacketing and insulated covers around process pipework, valves, and equipment.",
            "gallery_layout": "four-column",
            "gallery": [
                {"image": "core/images/services/thermal-insulation/thermal-insulation-plant-pipework.jpg", "alt": "Protective metal jacketing fitted around industrial pipework and equipment", "caption": "Insulated pipework in an industrial plant"},
                {"image": "core/images/services/thermal-insulation/thermal-insulation-technician-fitting.jpg", "alt": "IES technician fitting metal jacketing around a process valve", "caption": "Fitting insulation around a process valve"},
                {"image": "core/images/services/thermal-insulation/thermal-insulation-pipe-cladding.jpg", "alt": "Finished metal cladding around industrial pipes", "caption": "Protective cladding on process pipes"},
                {"image": "core/images/services/thermal-insulation/thermal-insulation-valve-jacket.jpg", "alt": "Metal insulation jacket fitted around an industrial valve and pipework", "caption": "Insulation detailing around a valve"},
                {"image": "core/images/services/thermal-insulation/thermal-insulation-metal-jacketing.jpg", "alt": "Formed sheet metal jacketing used for industrial insulation", "caption": "Formed metal jacketing components"},
                {"image": "core/images/services/thermal-insulation/thermal-insulation-process-pipework.jpg", "alt": "Insulated process pipework and fittings at an industrial facility", "caption": "Insulation across process pipework"},
            ],
        },
        "scaffolding": {
            "number": "02",
            "title": "Scaffolding",
            "image": "core/images/ies-scaffolding-team.png",
            "image_alt": "IES technicians working from scaffolding beneath an industrial structure",
            "image_layout": "portrait",
            "intro": "IES plans and provides temporary scaffolding access for inspection, maintenance, construction, and repair at height. Each arrangement is shaped by the work area, access requirements, task duration, and site conditions.",
            "overview": "Scaffolding creates a supported working platform and access route for tasks above ground level. The required configuration depends on the work, site layout, materials, and activity around the structure.",
            "capabilities": [
                "Access platforms for planned work at height",
                "Inspection and maintenance access",
                "Support for construction, repair, and installation",
                "Coordination around site operations",
            ],
            "quick_facts": [
                {"label": "Typical work", "value": "Inspection, maintenance, construction, and repair"},
                {"label": "Planning inputs", "value": "Task scope, access points, duration, site layout, and loading"},
                {"label": "Safe-use coordination", "value": "Competent-person responsibilities, inspection, and handover"},
            ],
            "gallery_layout": "five-column",
            "gallery_eyebrow": "Scaffolding in practice",
            "gallery_title": "On-site scaffolding work",
            "gallery_intro": "A selection of IES site photographs showing access structures and scaffolding activity in industrial and marine environments.",
            "approach": "IES works with the client to define access points, task sequence, and site interfaces. Project plans should also identify competent people responsible for scaffold design or erection, and the inspection and handover requirements before use.",
            "gallery": [
                {"image": "core/images/services/scaffolding/scaffolding-site-01.png", "alt": "A mobile scaffold tower positioned inside a large industrial tank", "caption": "Mobile scaffold access inside an industrial tank", "display_size": "compact"},
                {"image": "core/images/services/scaffolding/scaffolding-site-02.png", "alt": "Workers in orange protective clothing assembling scaffolding beside the sea", "caption": "Scaffolding work at a marine site", "display_size": "compact"},
                {"image": "core/images/services/scaffolding/scaffolding-site-03.png", "alt": "Technicians using scaffold access beneath an industrial structure", "caption": "Technicians working beneath an industrial structure", "display_size": "compact"},
                {"image": "core/images/services/scaffolding/scaffolding-site-04.png", "alt": "Workers and scaffold access among offshore process equipment", "caption": "Access and work coordination around process equipment", "display_size": "compact"},
                {"image": "core/images/services/scaffolding/scaffolding-site-05.png", "alt": "Technicians in safety equipment working from scaffolding on a yellow industrial structure", "caption": "Scaffolding activity at an industrial facility", "display_size": "compact"},
            ],
        },
        "rope-access": {
            "number": "04",
            "title": "Rope access",
            "image": "core/images/services/rope-access/rope-access-structure-02.png",
            "image_alt": "Two IES rope access technicians working beside elevated process equipment",
            "image_layout": "portrait",
            "intro": "IES provides rope access for planned inspection, maintenance, and other work in difficult-to-reach areas of industrial and marine assets.",
            "overview": "Rope-based access can help teams reach elevated or restricted areas where conventional access may be impractical. Each task is planned around the asset, work scope, and site conditions.",
            "capabilities": [
                "Access for inspection and maintenance",
                "High-level industrial structure access",
                "Marine asset and vessel access",
                "Work positioning and site coordination",
            ],
            "quick_facts": [
                {"label": "Typical applications", "value": "Planned inspection and maintenance"},
                {"label": "Work environments", "value": "Elevated structures, process equipment, and marine assets"},
                {"label": "Planning focus", "value": "Task scope, access assessment, permits, and site safety controls"},
            ],
            "approach": "Before work begins, IES coordinates the task scope, access assessment, permits, and safety controls with the client. Equipment, rescue arrangements, and work sequencing are confirmed against the approved plan and site procedures.",
            "gallery_eyebrow": "Rope access in practice",
            "gallery_title": "Work at height across industrial and marine sites",
            "gallery_intro": "These IES site photographs show technicians accessing elevated process structures and marine equipment using rope systems.",
            "gallery_layout": "four-column",
            "gallery": [
                {"image": "core/images/services/rope-access/rope-access-structure-01.png", "alt": "Two technicians using rope access beside elevated process equipment", "caption": "Team access around process equipment"},
                {"image": "core/images/services/rope-access/rope-access-structure-02.png", "alt": "Two IES rope access technicians working beside elevated process equipment", "caption": "Team access around elevated process equipment"},
                {"image": "core/images/services/rope-access/rope-access-marine-01.png", "alt": "Rope access technician working beside a vessel chain over the sea", "caption": "Marine rope access beside a vessel chain"},
                {"image": "core/images/services/rope-access/rope-access-marine-02.png", "alt": "Technician secured by rope while working on marine equipment", "caption": "Secured work positioning on a marine asset"},
            ],
        },
        "metal-welding": {
            "number": "03",
            "title": "Metal construction & welding",
            "image": "core/images/ies-metalwork-team.png",
            "image_alt": "Welder joining a steel component at a workbench in an industrial workshop",
            "image_layout": "portrait",
            "intro": "IES supports projects from workshop fabrication to on-site pipework and welding. Each assignment is aligned with the client’s specifications, site conditions, and coordination requirements.",
            "overview": "From workshop fabrication to work carried out on site, the service is shaped around the project scope and the client's technical requirements.",
            "capabilities": [
                "Metal fabrication and construction",
                "Piping work",
                "Welding",
                "Technical advisory",
            ],
            "quick_facts": [
                {"label": "Core work", "value": "Fabrication, piping, and welding"},
                {"label": "Work settings", "value": "Workshop and client sites"},
                {"label": "Coordination", "value": "Specifications, site conditions, and sequencing"},
            ],
            "featured_highlights": True,
            "approach": "Our team works with clients to clarify specifications, site conditions, and coordination needs for the planned work.",
            "approach_steps": [
                "Confirm scope and specifications",
                "Review site conditions",
                "Coordinate work sequencing",
                "Agree quality checks and handover",
            ],
            "gallery_eyebrow": "Metalwork in practice",
            "gallery_title": "Fabrication, welding & on-site work",
            "gallery_intro": "Project photographs show IES teams preparing steel, fabricating components, and carrying out welding in workshop and site environments.",
            "gallery_layout": "two-row",
            "gallery": [
                {"image": "core/images/services/metalwork/metalwork-feature-welding.png", "alt": "IES welders preparing and joining a large industrial pipe in a workshop", "caption": "Pipe preparation and welding"},
                {"image": "core/images/services/metalwork/metalwork-cutting-01.png", "alt": "IES technician cutting a steel plate with an angle grinder", "caption": "Steel plate cutting and preparation"},
                {"image": "core/images/services/metalwork/metalwork-cutting-02.png", "alt": "Technician using an angle grinder to prepare a steel plate", "caption": "Preparing steel for fabrication"},
                {"image": "core/images/ies-metalwork-team.png", "alt": "Welder joining a steel component at a workbench in an industrial workshop", "caption": "Workshop welding"},
                {"image": "core/images/services/metalwork/metalwork-pipe-welding.png", "alt": "Welder joining a large pipe at a flanged connection", "caption": "Welding a pipe connection"},
                {"image": "core/images/services/metalwork/metalwork-onsite-welding.png", "alt": "Welder carrying out work on an elevated industrial structure while secured with fall protection", "caption": "On-site welding with fall protection"},
            ],
        },
    }
    service = services.get(service_slug)
    if service is None:
        raise Http404("Service not found")
    return render(request, "core/service_detail.html", {"service": service})


def product(request):
    categories = ProductCategory.objects.filter(is_active=True).annotate(
        product_count=Count("products", filter=Q(products__is_active=True), distinct=True)
    )
    return render(request, "core/product.html", {"categories": categories})


def product_category(request, category_slug):
    category = get_object_or_404(ProductCategory, slug=category_slug, is_active=True)
    products = category.products.filter(is_active=True).prefetch_related("categories")
    return render(request, "core/product_category.html", {"category": category, "products": products})


def product_detail(request, product_slug):
    product = get_object_or_404(Product.objects.prefetch_related("categories"), slug=product_slug, is_active=True)
    errors = {}
    form_data = {"quantity": "1"}
    submitted = request.GET.get("enquiry") == "sent"
    if request.method == "POST":
        form_data = {key: request.POST.get(key, "").strip() for key in ("name", "organization", "email", "phone", "quantity", "message")}
        if not form_data["name"]:
            errors["name"] = "Enter your name."
        try:
            validate_email(form_data["email"])
        except ValidationError:
            errors["email"] = "Enter a valid email address."
        try:
            quantity = int(form_data["quantity"])
            if quantity < 1:
                raise ValueError
        except (TypeError, ValueError):
            quantity = 1
            errors["quantity"] = "Enter a quantity of at least one."
        if not errors:
            ProductEnquiry.objects.create(
                product=product,
                name=form_data["name"],
                organization=form_data["organization"],
                email=form_data["email"],
                phone=form_data["phone"],
                quantity=quantity,
                message=form_data["message"],
            )
            return redirect(f"{reverse('product-detail', kwargs={'product_slug': product.slug})}?enquiry=sent")
    return render(request, "core/product_detail.html", {
        "product": product,
        "errors": errors,
        "form_data": form_data,
        "submitted": submitted,
    })


def cart_add(request, product_slug):
    if request.method != "POST":
        return redirect("product-detail", product_slug=product_slug)
    product = get_object_or_404(Product, slug=product_slug, is_active=True)
    if product.availability == Product.Availability.UNAVAILABLE:
        return redirect("product-detail", product_slug=product.slug)
    try:
        quantity = max(1, min(999, int(request.POST.get("quantity", "1"))))
    except (TypeError, ValueError):
        quantity = 1
    cart = request.session.get("shopping_cart", {})
    product_id = str(product.pk)
    cart[product_id] = min(999, int(cart.get(product_id, 0)) + quantity)
    request.session["shopping_cart"] = cart
    next_url = request.POST.get("next", "")
    if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        return redirect(next_url)
    return redirect("cart")


def _cart_rows(request):
    cart = request.session.get("shopping_cart", {})
    products = Product.objects.filter(pk__in=cart.keys(), is_active=True).prefetch_related("categories")
    rows = []
    valid_cart = {}
    for item in products:
        try:
            quantity = max(1, min(999, int(cart.get(str(item.pk), 1))))
        except (TypeError, ValueError):
            continue
        valid_cart[str(item.pk)] = quantity
        rows.append({"product": item, "quantity": quantity, "line_total": item.price * quantity if item.price is not None else None})
    if valid_cart != cart:
        request.session["shopping_cart"] = valid_cart
    return rows


def cart(request):
    errors = {}
    form_data = {"name": "", "email": "", "phone": "", "organization": ""}
    submitted = request.GET.get("submitted") == "1"
    if request.method == "POST":
        action = request.POST.get("action", "")
        current_cart = request.session.get("shopping_cart", {})
        if action == "update":
            product_id = request.POST.get("product_id", "")
            try:
                quantity = int(request.POST.get("quantity", "1"))
                if quantity < 1 or quantity > 999:
                    raise ValueError
                if product_id in current_cart:
                    current_cart[product_id] = quantity
                    request.session["shopping_cart"] = current_cart
            except (TypeError, ValueError):
                pass
            return redirect("cart")
        if action == "remove":
            current_cart.pop(request.POST.get("product_id", ""), None)
            request.session["shopping_cart"] = current_cart
            return redirect("cart")
        if action == "clear":
            request.session["shopping_cart"] = {}
            return redirect("cart")
        if action == "submit":
            form_data = {key: request.POST.get(key, "").strip() for key in form_data}
            if not form_data["name"]:
                errors["name"] = "Enter your name."
            try:
                validate_email(form_data["email"])
            except ValidationError:
                errors["email"] = "Enter a valid email address."
            rows = _cart_rows(request)
            if not rows:
                errors["cart"] = "Add at least one available product before sending your request."
            if not errors:
                for row in rows:
                    item = row["product"]
                    price_note = f" Indicative guide price shown: {item.price:,.0f} FCFA each." if item.price is not None else " No guide price is currently listed."
                    ProductEnquiry.objects.create(
                        product=item,
                        name=form_data["name"],
                        organization=form_data["organization"],
                        email=form_data["email"],
                        phone=form_data["phone"],
                        quantity=row["quantity"],
                        message=f"Online shopping basket request. Please confirm current availability and final pricing.{price_note}",
                    )
                request.session["shopping_cart"] = {}
                return redirect(f"{reverse('cart')}?submitted=1")
    rows = _cart_rows(request)
    priced_subtotal = sum((row["line_total"] for row in rows if row["line_total"] is not None), start=0)
    has_unpriced = any(row["line_total"] is None for row in rows)
    return render(request, "core/cart.html", {
        "rows": rows,
        "errors": errors,
        "form_data": form_data,
        "submitted": submitted,
        "priced_subtotal": priced_subtotal,
        "has_unpriced": has_unpriced,
    })


def clients_partners(request):
    organisations = [
        {"name": "Sharaf Shipping Agency", "logo": "core/images/clients/sharaf-shipping-agency-updated.png"},
        {"name": "Golar LNG", "logo": "core/images/clients/golar-lng.png"},
        {"name": "Perenco", "logo": "core/images/clients/perenco.png"},
        {"name": "Addax Petroleum", "logo": "core/images/clients/addax-petroleum-updated.png"},
        {"name": "APAVE", "logo": "core/images/clients/apave.png"},
        {"name": "Omnium Services · Groupe SNEF", "logo": "core/images/clients/omnium-snef.png"},
        {"name": "SGS", "logo": "core/images/clients/sgs.png"},
        {"name": "SIMI", "logo": "core/images/clients/simi.png"},
        {"name": "Bureau Veritas", "logo": "core/images/clients/bureau-veritas.png"},
        {"name": "Port Autonome de Douala", "logo": "core/images/clients/port-autonome-douala.png"},
    ]
    return render(request, "core/clients_partners.html", {"organisations": organisations})


def vacancies(request):
    today = timezone.localdate()
    openings = JobVacancy.objects.filter(is_active=True).filter(
        Q(closing_date__isnull=True) | Q(closing_date__gte=today)
    ).order_by("closing_date", "-posted_at")
    return render(request, "core/vacancies.html", {"vacancies": openings})


def careers(request):
    submitted = False
    errors = {}
    form_data = {}
    if request.method == "POST":
        fields = (
            "name", "email", "phone", "city", "school", "program",
            "study_level", "area_of_interest", "start_date", "duration",
            "site_availability", "relevant_skills", "safety_certifications", "message",
        )
        form_data = {field: request.POST.get(field, "").strip() for field in fields}

        required_fields = {
            "name": "Enter your full name.",
            "email": "Enter a valid email address.",
            "phone": "Enter a phone number with country code.",
            "city": "Enter your city or town.",
            "school": "Enter your school or institution.",
            "program": "Enter your program or field of study.",
            "study_level": "Choose your current study level.",
            "area_of_interest": "Choose an area of interest.",
            "start_date": "Choose your preferred start date.",
            "duration": "Choose a preferred internship duration.",
            "site_availability": "Please answer the site-work availability question.",
            "message": "Tell us why you are interested in this internship.",
        }
        for field, message in required_fields.items():
            if not form_data[field]:
                errors[field] = message

        try:
            validate_email(form_data["email"])
        except ValidationError:
            errors["email"] = "Enter a valid email address."

        start_date = parse_date(form_data["start_date"])
        if form_data["start_date"] and not start_date:
            errors["start_date"] = "Enter a valid start date."
        elif start_date and start_date < timezone.localdate():
            errors["start_date"] = "Choose today or a future date."

        study_levels = {"Secondary school", "Vocational training", "University undergraduate", "Recent graduate", "Other"}
        durations = {"1–3 months", "3–6 months", "More than 6 months", "Other"}
        site_options = {"Yes", "No", "Depending on location"}
        areas = {
            "Scaffolding", "Welding and metal construction", "Rope access",
            "Protective coatings", "Industrial flooring", "Thermal insulation",
            "Offshore services", "Product supply", "Other",
        }
        if form_data["study_level"] and form_data["study_level"] not in study_levels:
            errors["study_level"] = "Choose a study level from the list."
        if form_data["duration"] and form_data["duration"] not in durations:
            errors["duration"] = "Choose a duration from the list."
        if form_data["site_availability"] and form_data["site_availability"] not in site_options:
            errors["site_availability"] = "Choose an answer from the list."
        if form_data["area_of_interest"] and form_data["area_of_interest"] not in areas:
            errors["area_of_interest"] = "Choose an area from the list."

        cv = request.FILES.get("cv")
        if not cv:
            errors["cv"] = "Upload your CV as a PDF."
        elif not cv.name.lower().endswith(".pdf") or cv.size > 5 * 1024 * 1024:
            errors["cv"] = "Upload a PDF file no larger than 5 MB."
        else:
            signature = cv.read(5)
            cv.seek(0)
            if signature != b"%PDF-":
                errors["cv"] = "The uploaded file does not appear to be a valid PDF."

        if request.POST.get("privacy_consent") != "on":
            errors["privacy_consent"] = "Please confirm the application privacy notice to continue."

        if not errors:
            InternshipApplication.objects.create(
                **{key: value for key, value in form_data.items() if key != "start_date"},
                start_date=start_date,
                cv=cv,
                privacy_consent=True,
            )
            submitted = True

    return render(request, "core/careers.html", {
        "submitted": submitted,
        "errors": errors,
        "form_data": form_data,
        "study_level_options": ["Secondary school", "Vocational training", "University undergraduate", "Recent graduate", "Other"],
        "duration_options": ["1–3 months", "3–6 months", "More than 6 months", "Other"],
        "site_options": ["Yes", "No", "Depending on location"],
        "area_options": [
            "Scaffolding", "Welding and metal construction", "Rope access",
            "Protective coatings", "Industrial flooring", "Thermal insulation",
            "Offshore services", "Product supply", "Other",
        ],
    })

