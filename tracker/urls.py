from    django.urls     import  path,include
from    .views          import  UserRegistrationView,UserLoginView,ExpenseViewSet
from    rest_framework  import  routers

router      =   routers.DefaultRouter()
router.register(r'expenses',ExpenseViewSet)
urlpatterns =   [
        path('register/',UserRegistrationView.as_view(),name='user-register'),
        path('login/',UserLoginView.as_view(),name='user-login'),
        path('',include(router.urls)),
        ]

