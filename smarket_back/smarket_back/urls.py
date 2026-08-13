from django.conf.urls import include
from django.contrib import admin
from django.urls import path
#by default we put / at the end
urlpatterns = [
    path('admin/', admin.site.urls),
    path('mercadona/', include('mercadona.urls')),
    path('users/', include('users.urls'))
]
