from django.urls import path
from . import views


urlpatterns = [
   path('auth/signup/', views.SignUpView.as_view(), name='signup'),
   
   path('cats/', views.all_cats, name='cat-list'),
   path('cats/new/', views.create_cats , name='cat-create'),
   path('cats/<int:id>', views.cat_details, name='cat-details'),
   path('cats/<int:id>/edit/', views.cat_update, name='cat-update'),
   path('cats/<int:id>/delete/', views.cat_delete, name='cat-delete'),
   
   path('vets/', views.VetListView.as_view(), name='vet-list'),   
   path('vets/<int:pk>/', views.VetDetailView.as_view(), name='vet-details'),
   path('vets/create/', views.VetCreateView.as_view(), name='vet-create'),
   path('vets/<int:pk>/edit/', views.VetUpdateView.as_view(), name='vet-update'),
   path('vets/<int:pk>/delete/', views.VetDeleteView.as_view(), name='vet-delete'),
   
]
