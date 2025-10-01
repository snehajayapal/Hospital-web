from django.urls import path
from.import views

urlpatterns = [
    path('',views.home,name='home'),
    path('add_patient/',views.add_patient,name='add_patient'),
    path('read_patient/',views.read_patient,name='read_patient'),
    path('update_patient/<int:sid>',views.update_patient,name='update_patient'),
    path('delete_patient/<int:id>',views.delete_patient,name='delete_patient'),
    path('patient/deleted-history/', views.deleted_history, name='deleted_history'),

    # Category CRUD
    path('category/add/', views.add_category, name='add_category'),
    path('category/list/', views.category_list, name='category_list'),
    path('consulting_patient/<str:consulting>/', views.consulting_patient, name='consulting_patient'),

]