from    django.shortcuts        import  render
from    .serializers            import  UserRegistrationSerializer,UserLoginSerializer,ExpenseSerializer
from    rest_framework          import  generics,status,viewsets
from    rest_framework.response import  Response
from    rest_framework.permissions  import  IsAuthenticated
from    django.urls             import  reverse
from    .models                 import  Expense
from    django_filters.rest_framework   import  DjangoFilterBackend
import  requests
import  django_filters

# Create your views here.
class   UserRegistrationView(generics.CreateAPIView):
    serializer_class    =   UserRegistrationSerializer
    permission_classes  =   []

    def post(self,request,*args,**kwargs):
        serializer      =   self.get_serializer(data=request.data)
        if  serializer.is_valid():
            user        =   serializer.save()
            return  Response({'username':user.username},status=status.HTTP_201_CREATED)
        return  Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class   UserLoginView(generics.CreateAPIView):
    serializer_class    =   UserLoginSerializer
    permission_classes  =   []

    def post(self,request,*args,**kwargs):
        serializer      =   self.get_serializer(data=request.data)
        if  serializer.is_valid(raise_exception=True):
            payload     =   {
                    'username':request.data.get('username'),
                    'password':request.data.get('password')
                    }
            jwturl      =   request.build_absolute_uri(reverse('token_obtain_pair'))
            jwtresp     =   requests.post(jwturl,data=payload)
            jwt         =   jwtresp.json()['access']
            resp        =   Response({'access':jwt},status=status.HTTP_200_OK)
            resp['Authorization']   =   f'Bearer {jwt}'
            return resp
        return  Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class   ExpenseViewSet(viewsets.ModelViewSet):
    permission_classes  =   [IsAuthenticated]
    serializer_class    =   ExpenseSerializer
    queryset            =   Expense.objects.all().order_by('-date_created')
    filterset_fields    =   ['category','date_created']
