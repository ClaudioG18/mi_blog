from django.urls import path
from .views import MyLogin, MyLogout, Register, ProfileUpdate

urlpatterns = [
    path('login/', MyLogin.as_view(), name='login'),
    path('logout/', MyLogout.as_view(), name='logout'),
    path('signup/', Register.as_view(), name='signup'),
    path('profile/', ProfileUpdate.as_view(), name='profile_edit'),
]