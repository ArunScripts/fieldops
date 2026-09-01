from django.urls import path
from .views import MeView
from .views import MeView, DispatcherOnlyPingView

urlpatterns = [
    path('me/', MeView.as_view(), name='user-me'),
    path('dispatcher-ping/', DispatcherOnlyPingView.as_view(), name='dispatcher-ping'),
]