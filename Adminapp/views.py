from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from Adminapp.models import DonorDb, BloodRequestDb


# Create your views here.
def dashboard(request):
    total_donors = DonorDb.objects.count()
    available_donors = DonorDb.objects.filter(availability='Available').count()
    total_requests = BloodRequestDb.objects.count()
    emergency_requests = BloodRequestDb.objects.filter(request_type='Emergency').count()
    return render(request, "dashboard.html", {
        'total_donors': total_donors,
        'available_donors': available_donors,
        'total_requests': total_requests,
        'emergency_requests': emergency_requests,
    })


def add_donor(request):
    return render(request, "add_donor.html")


def save_donor(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        age = request.POST.get('age')
        blood_group = request.POST.get('blood_group')
        gender = request.POST.get('gender')
        district = request.POST.get('district')
        availability = request.POST.get('availability')
        address = request.POST.get('address')
        image = request.FILES.get('image')

        # Check if donor with same phone already exists
        if DonorDb.objects.filter(phone=phone).exists():
            return render(request, "add_donor.html", {
                'error': 'A donor with phone number ' + phone + ' already exists!'
            })

        obj = DonorDb(name=name, email=email, phone=phone, age=age,
                      blood_group=blood_group, gender=gender, district=district,
                      availability=availability, address=address)
        if image:
            obj.image = image
        obj.save()
        return redirect('view_donor')


def view_donor(request):
    donors = DonorDb.objects.all()
    return render(request, "view_donor.html", {'donors': donors})


def edit_donor(request, donor_id):
    data = DonorDb.objects.get(id=donor_id)
    return render(request, "edit_donor.html", {'data': data})


def update_donor(request, donor_id):
    if request.method == "POST":
        donor = DonorDb.objects.get(id=donor_id)
        donor.name = request.POST.get('name')
        donor.email = request.POST.get('email')
        donor.phone = request.POST.get('phone')
        donor.age = request.POST.get('age')
        donor.blood_group = request.POST.get('blood_group')
        donor.gender = request.POST.get('gender')
        donor.district = request.POST.get('district')
        donor.availability = request.POST.get('availability')
        donor.address = request.POST.get('address')
        if request.FILES.get('image'):
            donor.image = request.FILES.get('image')
        donor.save()
        return redirect(view_donor)


def delete_donor(request, donor_id):
    DonorDb.objects.filter(id=donor_id).delete()
    return redirect(view_donor)


def add_request(request):
    return render(request, "add_request.html")


def save_request(request):
    if request.method == "POST":
        patient_name = request.POST.get('patient_name')
        contact = request.POST.get('contact')
        blood_group = request.POST.get('blood_group')
        units = request.POST.get('units')
        hospital = request.POST.get('hospital')
        district = request.POST.get('district')
        request_type = request.POST.get('request_type')
        reason = request.POST.get('reason')
        obj = BloodRequestDb(
            patient_name=patient_name, contact=contact, blood_group=blood_group,
            units=units, hospital=hospital, district=district,
            request_type=request_type, reason=reason
        )
        obj.save()
        return redirect(view_request)


def view_request(request):
    requests = BloodRequestDb.objects.all()
    return render(request, "view_request.html", {'requests': requests})


def edit_request(request, request_id):
    data = BloodRequestDb.objects.get(id=request_id)
    return render(request, "edit_request.html", {'data': data})


def update_request(request, request_id):
    if request.method == "POST":
        req = BloodRequestDb.objects.get(id=request_id)
        req.patient_name = request.POST.get('patient_name')
        req.contact = request.POST.get('contact')
        req.blood_group = request.POST.get('blood_group')
        req.units = request.POST.get('units')
        req.hospital = request.POST.get('hospital')
        req.district = request.POST.get('district')
        req.request_type = request.POST.get('request_type')
        req.reason = request.POST.get('reason')
        req.save()
        return redirect(view_request)


def delete_request(request, request_id):
    BloodRequestDb.objects.filter(id=request_id).delete()
    return redirect(view_request)


def login_page(request):
    return render(request, "admin_loginpage.html")


def admin_login(request):
    if request.method == "POST":
        uname = request.POST.get('username')
        pswd = request.POST.get('password')
        if User.objects.filter(username=uname).exists():
            user = authenticate(username=uname, password=pswd)
            if user is not None:
                login(request, user)
                request.session['username'] = uname
                return redirect(dashboard)
            else:
                return redirect(login_page)
        else:
            return redirect(login_page)


def admin_logout(request):
    request.session.pop('username', None)
    return redirect(login_page)

def update_status(request, request_id):
    if request.method=="POST":
        obj=BloodRequestDb.objects.get(id=request_id)
        obj.status=request.POST.get('status')
        obj.save()
        return redirect('view_request')