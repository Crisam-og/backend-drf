from rest_framework import serializers
from .models import User, Distrito, Reporte
from django.utils.text import slugify

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['nombre','apellidos','email', 'password', 'phone_number', 'address']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        # Generar username único basado en el correo electrónico
        username = slugify(validated_data['email'].split('@')[0])

        user = User(
            username=username,
            nombre=validated_data['nombre'],
            apellidos=validated_data['apellidos'],
            email=validated_data['email'],
            phone_number=validated_data['phone_number'],
            address=validated_data['address'],
            is_client=True
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(style={'input_type': 'password'}, trim_whitespace=False)

class DistritoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Distrito
        fields = ['id','nombre_distrito']


class ReporteSerializer(serializers.ModelSerializer):
    cliente = ClientSerializer()
    distrito = DistritoSerializer()
    class Meta:
        model = Reporte
        fields = '__all__'

class ReporteSerializerPost(serializers.ModelSerializer):
    class Meta:
        model = Reporte
        fields = '__all__'

class DistritoSerializerPost(serializers.ModelSerializer):
    class Meta:
        model = Distrito
        fields = '__all__'