# Viewset router

# from .views import *
# from rest_framework.routers import DefaultRouter
# router = DefaultRouter()
# router.register(r'users', studentViewSet, basename='student')
# urlpatterns = router.urls


# Model Viewset router
from .views import *
from rest_framework.routers import DefaultRouter
router = DefaultRouter()
router.register(r'students', StudentViewSet, basename='student')
urlpatterns = router.urls