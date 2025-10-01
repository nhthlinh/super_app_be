from rest_framework import serializers

class LoginInputSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True)

    def validate(self, data):
        if not data.get("email") or not data.get("password"):
            raise serializers.ValidationError("Email and password are required.")
        
        return data

class RegisterInputSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(required=True)
    first_name = serializers.CharField(required=True)
    last_name = serializers.CharField(required=True)

    def validate(self, data):
        if not data.get("email") or not data.get("password") or not data.get("first_name") or not data.get("last_name"):
            raise serializers.ValidationError("All fields are required.")
        return data
        
class UserOutputSerializer(serializers.Serializer):
    uuid = serializers.IntegerField()
    email = serializers.EmailField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
    token = serializers.CharField()
    refresh = serializers.CharField()
