
from django.urls import path
from Adminapp import views

urlpatterns = [
    path('dashboard/', views.dashboard, name="dashboard"),
    path('admin_loginpage/', views.login_page, name="admin_loginpage"),
    path('admin_login/', views.admin_login, name="admin_login"),
    path('admin_logout/', views.admin_logout, name="admin_logout"),

    # Donor URLs
    path('add_donor/', views.add_donor, name="add_donor"),
    path('save_donor/', views.save_donor, name="save_donor"),
    path('view_donor/', views.view_donor, name="view_donor"),
    path('edit_donor/<int:donor_id>/', views.edit_donor, name="edit_donor"),
    path('update_donor/<int:donor_id>/', views.update_donor, name="update_donor"),
    path('delete_donor/<int:donor_id>/', views.delete_donor, name="delete_donor"),

    # Blood Request URLs
    path('add_request/', views.add_request, name="add_request"),
    path('save_request/', views.save_request, name="save_request"),
    path('view_request/', views.view_request, name="view_request"),
    path('edit_request/<int:request_id>/', views.edit_request, name="edit_request"),
    path('update_request/<int:request_id>/', views.update_request, name="update_request"),
    path('delete_request/<int:request_id>/', views.delete_request, name="delete_request"),
path('update_status/<int:request_id>/',views.update_status,name="update_status")
]