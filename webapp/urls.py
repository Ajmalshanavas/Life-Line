from django.urls import path
from webapp import views

urlpatterns=[
path('home/',views.home,name="home"),
path('about/',views.about,name="about"),
path('all_donors/',views.all_donors,name="all_donors"),
path('filtered_donors/<blood_group>/',views.filtered_donors,name="filtered_donors"),
path('single_donor/<int:donor_id>/',views.single_donor,name="single_donor"),
path('contact/',views.contact,name="contact"),
path('save_contact/',views.save_contact,name="save_contact"),
path('request_blood/',views.request_blood,name="request_blood"),
path('save_request/',views.save_request,name="save_request"),
path('Sign_in/',views.Sign_in,name="Sign_in"),
path('Sign_up/',views.Sign_up,name="Sign_up"),
path('save_registration/',views.save_registration,name="save_registration"),
path('user_login/',views.user_login,name="user_login"),
path('user_logout/',views.user_logout,name="user_logout"),
path('my_requests/', views.my_requests, name="my_requests")
]
