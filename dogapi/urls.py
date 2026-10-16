from rest_framework.routers import SimpleRouter

from .views import BreedViewSet, DogViewSet


class OptionalSlashRouter(SimpleRouter):
    def __init__(self):
        super().__init__(trailing_slash=False)
        self.trailing_slash = "/?"


router = OptionalSlashRouter()
router.register("dogs", DogViewSet, basename="dog")
router.register("breeds", BreedViewSet, basename="breed")

urlpatterns = router.urls
