from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from webapp.models import ContactDb, RegistrationDb
from Adminapp.models import DonorDb, BloodRequestDb

# Create your views here.
def home(request):
    donors=DonorDb.objects.all()
    available_donors=DonorDb.objects.filter(availability='Available')
    return render(request,"home.html",{'donors':donors,'available_donors':available_donors})

def about(request):
    return render(request,"about.html")

def all_donors(request):
    donors=DonorDb.objects.order_by('-id')
    return render(request,"all_donors.html",{'donors':donors})

def filtered_donors(request,blood_group):
    donors_filtered=DonorDb.objects.filter(blood_group=blood_group,availability='Available')
    return render(request,"filtered_donors.html",{'donors_filtered':donors_filtered,'blood_group':blood_group})

def single_donor(request,donor_id):
    single_item=DonorDb.objects.get(id=donor_id)
    return render(request,"single_donor.html",{'single_item':single_item})

def contact(request):
    return render(request,"contact.html")

def save_contact(request):
    if request.method=="POST":
        name=request.POST.get('Name')
        email=request.POST.get('Email')
        message=request.POST.get('Message')
        obj=ContactDb(Name=name,Email=email,Message=message)
        obj.save()
        return redirect(contact)

def request_blood(request):
    # must be logged in
    if not request.session.get('username'):
        return redirect('Sign_in')
    return render(request, "request_blood.html")

def save_request(request):
    if request.method == "POST":
        if not request.session.get('username'):
            return redirect('Sign_in')
        patient_name = request.POST.get('patient_name')
        contact = request.POST.get('contact')
        blood_group = request.POST.get('blood_group')
        units = request.POST.get('units')
        hospital = request.POST.get('hospital')
        district = request.POST.get('district')
        request_type = request.POST.get('request_type')
        reason = request.POST.get('reason')
        username = request.session.get('username')  # saves who made the request
        obj = BloodRequestDb(
            username=username,
            patient_name=patient_name, contact=contact, blood_group=blood_group,
            units=units, hospital=hospital, district=district,
            request_type=request_type, reason=reason,
            status='Pending'
        )
        obj.save()
        return render(request, "request_blood.html", {'success': True})

def Sign_in(request):
    return render(request,"Sign_in.html")

def Sign_up(request):
    return render(request,"Sign_up.html")

def save_registration(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        password1 = request.POST.get('password1', '')


        if len(username) < 3:
            return render(request, "Sign_up.html", {'error': 'Username must be at least 3 characters.'})
        if not username.isalnum():
            return render(request, "Sign_up.html", {'error': 'Username can only contain letters and numbers.'})

        # Password validation
        if len(password) < 6:
            return render(request, "Sign_up.html", {'error': 'Password must be at least 6 characters.'})
        if password != password1:
            return render(request, "Sign_up.html", {'error': 'Passwords do not match.'})

        # Duplicate checks
        if RegistrationDb.objects.filter(username=username).exists():
            return render(request, "Sign_up.html", {'error': 'Username already taken. Please choose another.'})
        if RegistrationDb.objects.filter(email=email).exists():
            return render(request, "Sign_up.html", {'error': 'An account with this email already exists.'})

        obj = RegistrationDb(username=username, email=email, password=password, password1=password1)
        obj.save()
        return redirect('Sign_in')

def user_login(request):
    if request.method == "POST":
        uname = request.POST.get('username', '').strip()
        pswd = request.POST.get('password', '')

        # Basic field checks
        if not uname or not pswd:
            return render(request, "Sign_in.html", {'error': True})

        if RegistrationDb.objects.filter(username=uname, password=pswd).exists():
            request.session['username'] = uname
            request.session['password'] = pswd
            return redirect(home)
        else:
            return render(request, "Sign_in.html", {'error': True})
    else:
        return redirect(Sign_in)

def user_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(home)

def my_requests(request):

    if not request.session.get('username'):
        return redirect('Sign_in')
    username = request.session.get('username')
    my_reqs = BloodRequestDb.objects.filter(username=username).order_by('-id')
    return render(request, "my_requests.html", {'my_reqs': my_reqs})