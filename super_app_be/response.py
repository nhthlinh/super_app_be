from rest_framework.response import Response

from rest_framework import serializers


class BaseResponseSerializer(serializers.Serializer):
    code = serializers.CharField()
    message = serializers.CharField()
    data = serializers.JSONField(allow_null=True)
    error = serializers.JSONField(allow_null=True)


class BaseResponse:
    @staticmethod
    def success_response(data=None, message="Success", status_code=200, code="Success"):
        response_data = {
            "code": code,
            "message": message,
            "data": data,
            "error": None,
        }
        serializer = BaseResponseSerializer(response_data)
        return Response(serializer.data, status=status_code)

    @staticmethod
    def error_response(message="Error", code="ERROR", details=None, status_code=400):
        response_data = {
            "code": code,
            "message": message,
            "data": None,
            "error": {"code": code, "details": details},
        }
        serializer = BaseResponseSerializer(response_data)
        return Response(serializer.data, status=status_code)
