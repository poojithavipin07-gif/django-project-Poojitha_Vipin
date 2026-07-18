from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from .models import *


def _has_form_access(user, allowed_roles):
    return user.is_authenticated and user.role in allowed_roles


def _deny_access(request):
    messages.error(request, "You do not have permission to access this page.")
    return redirect("dashboard")


# Create your views here.
def home(request):
    return render(request, "accounts/login.html")


def log_in(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, "Login successful.")
            return redirect("dashboard")

        messages.error(request, "Invalid username or password.")

    return render(request, "accounts/login.html")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email", "")
        name = request.POST.get("name")
        age = request.POST.get("age")
        password = request.POST.get("password")
        role = request.POST.get("role", "none")

        if username and name and password:
            Register.objects.create_user(
                username=username,
                email=email,
                password=password,
                name=name,
                age=int(age or 0),
                role=role,
            )
            messages.success(request, "Account created successfully. Please log in.")
            return redirect("log_in")

    return render(request, "accounts/register.html")


@login_required
def profile(request):
    return render(request, "accounts/profile.html")


@login_required
def log_out(request):
    logout(request)
    return render(request, "accounts/login.html")

# --------------------------------------------------------------------
@login_required
def child_cd(request):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)
    return render(request, "child_management/child_confirm_delete.html")

@login_required
def child_detail(request, child_id):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)
    else:
        child = get_object_or_404(Child, pk=child_id)
        return render(request, "child_management/child_detail.html", {"child": child})

@login_required
def child_update(request, child_id):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)
    child = get_object_or_404(Child, pk=child_id)
    if request.method == "POST":
        child.full_name = request.POST.get("full_name")
        child.gender = request.POST.get("gender")
        child.age = request.POST.get("age")
        child.orphanages = request.POST.get("orphanages")
        child.save()
        return redirect("child_list")
    return render(request, "child_management/child_update.html", {"child": child})

@login_required
def child_delete(request, child_id):
    child = get_object_or_404(Child, pk=child_id)
    if request.method == "POST":
        child.delete()
        return redirect("child_list")
    return render(request, "child_management/child_delete.html", {"child": child})



@login_required
def child_form(request):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)

    if request.method == "POST":
        full_name = request.POST.get("full_name")
        gender = request.POST.get("gender")
        age = request.POST.get("age")
        orphanages = request.POST.get("orphanages")

        Child.objects.create(
            full_name=full_name,
            gender=gender,
            age=age,
            orphanages=orphanages,
        )
        return redirect("child_list")

    return render(request, "child_management/child_form.html")

@login_required
def child_list(request):
    children = Child.objects.all()
    return render(request, "child_management/child_list.html", {"children": children})

@login_required
def health_cd(request):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)
    return render(request, "child_management/health_confirm_delete.html")


@login_required
def health_form(request):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)
    return render(request, "child_management/health_form.html")
# --------------------------------------------------------------------

@login_required
def nutrition_detail(request, nutrition_id):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)
    else:
        nutrition = get_object_or_404(Nutrition, pk=nutrition_id)
    return render(request, "nutrition/nutrition_detail.html", {"nutrition": nutrition})

@login_required
def nutrition_update(request, nutrition_id):
    nutrition = get_object_or_404(Nutrition, pk=nutrition_id)
    if request.method == "POST":
        nutrition.child_id = request.POST.get("child_id")
        nutrition.meal_type = request.POST.get("meal_type")
        nutrition.date = request.POST.get("date")
        nutrition.calories = request.POST.get("calories")
        nutrition.protein = request.POST.get("protein")
        nutrition.carbohydrates = request.POST.get("carbohydrates")
        nutrition.fats = request.POST.get("fats")
        nutrition.vitamins = request.POST.get("vitamins")
        nutrition.minerals = request.POST.get("minerals")
        nutrition.notes = request.POST.get("notes")
        nutrition.save()
        return redirect("nutrition_list")
    return render(request, "nutrition/nutrition_update.html", {"nutrition": nutrition})

@login_required
def nutrition_delete(request, nutrition_id):
    nutrition = get_object_or_404(Nutrition, pk=nutrition_id)
    if request.method == "POST":
        nutrition.delete()
        return redirect("nutrition_list")
    return render(request, "nutrition/nutrition_delete.html", {"nutrition": nutrition})


@login_required
def nutrition_form(request):
    if not _has_form_access(request.user, ["admin", "staff"]):
        return _deny_access(request)

    if request.method == "POST":
        meal_name = request.POST.get("meal_name")
        meal_date = request.POST.get("meal_date")
        meal_time = request.POST.get("meal_time")
        food_items = request.POST.get("food_items")
        nutritional_info = request.POST.get("nutritional_info")
        age_group = request.POST.get("age_group")
        dietary_type = request.POST.get("dietary_type")
        portion_size = request.POST.get("portion_size")
        meal_status = request.POST.get("meal_status")
        feedback_notes = request.POST.get("feedback_notes")

        Nutrition.objects.create(
            meal_name=meal_name,
            meal_date=meal_date,
            meal_time=meal_time,
            food_items=food_items,
            nutritional_info=nutritional_info,
            age_group=age_group,
            dietary_type=dietary_type,
            portion_size=portion_size,
            meal_status=meal_status,
            feedback_notes=feedback_notes,
        )
        return redirect("nutri_list")

    return render(request, "nutrition/nutrition_form.html")

@login_required
def nutrition_list(request):
    nutrition_records = Nutrition.objects.all()
    return render(request, "nutrition/nutrition_list.html", {"nutrition_records": nutrition_records})
# --------------------------------------------------------------------

@login_required
def dashboard(request):
    child_count = Child.objects.count()
    nutrition_count = Nutrition.objects.count()
    donation_count = Donation.objects.count()
    sponsor_count = Sponsor.objects.count()

    context = {
        "child_count": child_count,
        "nutrition_count": nutrition_count,
        "donation_count": donation_count,
        "health_count": sponsor_count,
    }
    return render(request, "reports/dashboard.html", context)

# --------------------------------------------------------------------

@login_required
def donation_details(request, donation_id):
    if not _has_form_access(request.user, ["admin", "staff","none"]):
        return _deny_access(request)
    else:
        donation = get_object_or_404(Donation, pk=donation_id)
        return render(request, "sponsors/donation_details.html", {"donation": donation})

@login_required
def donation_update(request, donation_id):
    donation = get_object_or_404(Donation, pk=donation_id)
    if request.method == "POST":
        donation.donor_id = request.POST.get("donor_id")
        donation.full_name = request.POST.get("full_name")
        donation.contact_info = request.POST.get("contact_info")
        donation.donation_date = request.POST.get("donation_date")
        donation.donation_amount = request.POST.get("donation_amount")
        donation.donation_type = request.POST.get("donation_type")
        donation.payment_method = request.POST.get("payment_method")
        donation.purpose = request.POST.get("purpose")
        donation.receipt_number = request.POST.get("receipt_number")
        donation.acknowledgment_status = request.POST.get("acknowledgment_status")
        donation.notes = request.POST.get("notes")
        donation.save()
        return redirect("donation_list")
    return render(request, "sponsors/donation_update.html", {"donation": donation})

@login_required
def donation_delete(request, donation_id):
    donation = get_object_or_404(Donation, pk=donation_id)
    if request.method == "POST":
        donation.delete()
        return redirect("donation_list")
    return render(request, "sponsors/donation_delete.html", {"donation": donation})


@login_required
def donation_form(request):
    if not _has_form_access(request.user, ["admin", "staff","none"]):
        return _deny_access(request)

    if request.method == "POST":
        donor_id = request.POST.get("donor_id")
        full_name = request.POST.get("full_name")
        contact_info = request.POST.get("contact_info")
        donation_date = request.POST.get("donation_date")
        donation_amount = request.POST.get("donation_amount")
        donation_type = request.POST.get("donation_type")
        payment_method = request.POST.get("payment_method")
        purpose = request.POST.get("purpose")
        receipt_number = request.POST.get("receipt_number")
        acknowledgment_status = request.POST.get("acknowledgment_status")
        notes = request.POST.get("notes")

        Donation.objects.create(
            donor_id=donor_id,
            full_name=full_name,
            contact_info=contact_info,
            donation_date=donation_date,
            donation_amount=donation_amount,
            donation_type=donation_type,
            payment_method=payment_method,
            purpose=purpose,
            receipt_number=receipt_number,
            acknowledgment_status=acknowledgment_status,
            notes=notes,
        )
        return redirect("donation_list")

    return render(request, "sponsors/donation_form.html")

@login_required
def donation_list(request):
    donations = Donation.objects.all()
    return render(request, "sponsors/donation_list.html", {"donations": donations})

@login_required
def sponsor_cd(request, sponsor_id):
    if not _has_form_access(request.user, ["admin", "staff", "sponsor"]):
        return _deny_access(request)
    else:
        sponsor = get_object_or_404(Sponsor, pk=sponsor_id)
    return render(request, "sponsors/sponsor_detail.html", {"sponsor": sponsor})

def sponsor_update(request, sponsor_id):
    sponsor = get_object_or_404(Sponsor, pk=sponsor_id)
    if request.method == "POST":
        sponsor.full_name = request.POST.get("full_name")
        sponsor.organization_name = request.POST.get("organization_name")
        sponsor.contact_info = request.POST.get("contact_info")
        sponsor.sponsorship_type = request.POST.get("sponsorship_type")
        sponsor.child_id = request.POST.get("child_id")
        sponsor.orphanage_id = request.POST.get("orphanage_id")
        sponsor.start_date = request.POST.get("start_date")
        sponsor.end_date = request.POST.get("end_date")
        sponsor.contribution_frequency = request.POST.get("contribution_frequency")
        sponsor.contribution_amount = request.POST.get("contribution_amount")
        sponsor.payment_method = request.POST.get("payment_method")
        sponsor.status = request.POST.get("status")
        sponsor.notes = request.POST.get("notes")
        sponsor.save()
        return redirect("sponsor_list")
    return render(request, "sponsors/sponsor_update.html", {"sponsor": sponsor})


# Delete sponsor
@login_required
def sponsor_delete(request, sponsor_id):
    sponsor = get_object_or_404(Sponsor, pk=sponsor_id)
    if request.method == "POST":
        sponsor.delete()
        return redirect("sponsor_list") 
    return render(request, "sponsors/sponsor_delete.html", {"sponsor": sponsor})

    



@login_required
def sponsor_form(request):
    if not _has_form_access(request.user, ["admin", "staff"]) and not _has_form_access(request.user, ["sponsor"]):
        return _deny_access(request)

    if request.method == "POST":
        full_name = request.POST.get("full_name")
        organization_name = request.POST.get("organization_name")
        contact_info = request.POST.get("contact_info")
        sponsorship_type = request.POST.get("sponsorship_type")
        child_id = request.POST.get("child_id")
        orphanage_id = request.POST.get("orphanage_id")
        start_date = request.POST.get("start_date")
        end_date = request.POST.get("end_date")
        contribution_frequency = request.POST.get("contribution_frequency")
        contribution_amount = request.POST.get("contribution_amount")
        payment_method = request.POST.get("payment_method")
        status = request.POST.get("status")
        notes = request.POST.get("notes")

        Sponsor.objects.create(
            full_name=full_name,
            organization_name=organization_name,
            contact_info=contact_info,
            sponsorship_type=sponsorship_type,
            child_id=child_id,
            orphanage_id=orphanage_id,
            start_date=start_date,
            end_date=end_date,
            contribution_frequency=contribution_frequency,
            contribution_amount=contribution_amount,
            payment_method=payment_method,
            status=status,
            notes=notes,
        )
        return redirect("sponsor_list")

    return render(request, "sponsors/sponsor_form.html")

@login_required
def sponsor_list(request):
    sponsors = Sponsor.objects.all()
    return render(request, "sponsors/sponsor_list.html", {"sponsors": sponsors})

    

# def signup(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         age = request.POST.get("age")
#         username = request.POST.get("username")
#         password = request.POST.get("password")

#         Register.objects.create_user(
#             username=username,
#             password=password,
#             name=name,
#             age=age
#         )

#         return redirect("home")

#     return render(request, "signup.html")