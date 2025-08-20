from django.urls import path
from .views import staff_management, add_staff, view_staff, edit_staff, delete_staff


urlpatterns = [
    path('', staff_management, name='staff_management'),
    path('add-staff/', add_staff, name='add_staff'),
    path('view-staff/', view_staff, name='view_staff'),
    path('edit-staff/<int:staff_id>/', edit_staff, name='edit_staff'),
    path('delete-staff/<int:staff_id>/', delete_staff, name='delete_staff'),
]
