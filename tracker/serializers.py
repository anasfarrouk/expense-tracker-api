from    django.contrib.auth.models  import  User
from    django.contrib.auth         import  authenticate
from    rest_framework              import  serializers
from    .models                     import  Expense

class   UserRegistrationSerializer(serializers.ModelSerializer):
    password    =   serializers.CharField(write_only=True)

    class   Meta:
        model   =   User
        fields  =   ['username','email','password']
        extra_kwargs    =   {'password':{'required':True}}

    def create(self,validated_data):
        user    =   User(
                username=validated_data['username'],
                email=validated_data['email']
                )
        user.set_password(validated_data['password'])
        user.save()
        return  user

class   UserLoginSerializer(serializers.ModelSerializer):
    username            =   serializers.CharField()
    password            =   serializers.CharField(write_only=True)

    class Meta:
        model           =   User
        fields          =   ['username','password']
        extra_kwargs    =   {'password':{'required':True}}

    def validate(self,attrs):
        user            =   authenticate(username=attrs['username'],password=attrs['password'])
        if  user    is  None:
            raise   serializers.ValidationError('Invalid username or password')
        attrs['user']   =   user
        return  attrs

class   ExpenseSerializer(serializers.ModelSerializer):
    class   Meta:
        model           =   Expense
        fields          =   ['id','amount','category','date_created','date_updated']
        read_only_fields=   ['id','date_created','date_updated']

