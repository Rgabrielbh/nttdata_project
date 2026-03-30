from rest_framework.routers import DefaultRouter
from .views_api import CentroCustoViewSet

router = DefaultRouter()
router.register("", CentroCustoViewSet, basename="centrocusto")
urlpatterns = router.urls