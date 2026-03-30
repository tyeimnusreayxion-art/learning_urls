from django.urls import path
from django. urls import include

urlpatterns = [
    path('', include('app_one.urls')),
    path('app_two/', include('app_two.urls')),
    path('app_four/', include('app_four.urls'))
]
    

