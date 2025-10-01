from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from miniapps.serializer import CreatePaymentInputSerializer, OpenMiniAppSerializer
from super_app_be.response import BaseResponse
from .models import MiniApp, MiniAppAPI, MiniAppTransaction, APIAction, TransactionStatus

import jwt
import datetime
from rest_framework.decorators import api_view

@api_view(["GET"])
def miniapp_list(request):
    miniapps = MiniApp.objects.filter(is_active=True)
    data = [
        {
            "uuid": app.uuid,
            "name": app.name,
            "description": app.description,
            "icon": app.icon,
        } 
        for app in miniapps
    ]
    return BaseResponse.success_response(data)


class OpenMiniAppView(APIView):
    def post(self, request):
        serializer = OpenMiniAppSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # 1. Lấy miniapp
        miniapp = get_object_or_404(
            MiniApp,
            uuid=serializer.validated_data['miniapp_uuid'],
            is_active=True
        )

        # 2. Lấy user_uuid
        user_uuid = str(serializer.validated_data['user_uuid'])

        # 3. Chuẩn bị payload
        payload = {
            "sub": user_uuid,
            "miniapp_uuid": miniapp.uuid,
            "iat": datetime.datetime.now(datetime.timezone.utc),
            "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30),  # hết hạn sau 30 phút
        }

        # 4. Ký JWT bằng private key (RS256)
        PRIVATE_KEY = f"-----BEGIN PRIVATE KEY-----\n{miniapp.miniapp_key}\n-----END PRIVATE KEY-----"

        token = jwt.encode(
            payload,
            PRIVATE_KEY,
            algorithm="RS256"
        )

        # 5. Lấy URL từ config
        api_config = get_object_or_404(
            MiniAppAPI,
            mini_app_id=int(miniapp.id),
            action=APIAction.OPEN_MINIAPP
        )

        miniapp_url = f"{api_config.url}?token={token}"

        return BaseResponse.success_response({
            "miniapp_url": miniapp_url
        })

class CreatePaymentView(APIView):
    def post(self, request):
        serializer = CreatePaymentInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # # 1. Lấy miniapp
        # miniapp = get_object_or_404(
        #     MiniApp,
        #     uuid=serializer.validated_data['miniapp_uuid'],
        #     is_active=True
        # )

        # # 2. Lấy user_uuid
        # user_uuid = str(serializer.validated_data['user_uuid'])

        # # 3. Chuẩn bị payload
        # payload = {
        #     "sub": user_uuid,
        #     "miniapp_uuid": miniapp.uuid,
        #     "iat": datetime.datetime.now(datetime.timezone.utc),
        #     "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=30),  # hết hạn sau 30 phút
        # }

        # # 4. Ký JWT bằng private key (RS256)
        # PRIVATE_KEY = f"-----BEGIN PRIVATE KEY-----\n{miniapp.miniapp_key}\n-----END PRIVATE KEY-----"

        # token = jwt.encode(
        #     payload,
        #     PRIVATE_KEY,
        #     algorithm="RS256"
        # )

        # # 5. Lấy URL từ config
        # api_config = get_object_or_404(
        #     MiniAppAPI,
        #     mini_app_id=int(miniapp.id),
        #     action=APIAction.CREATE_PAYMENT
        # )

        # miniapp_url = f"{api_config.url}?token={token}"

        return BaseResponse.success_response({
            "message": "Create payment endpoint - to be implemented"
            # "miniapp_url": miniapp_url
        })


# class BeforePaymentView(APIView):
#     def post(self, request):
#         serializer = PaymentActionSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         tx = get_object_or_404(MiniAppTransaction, id=serializer.validated_data['transaction_id'])
#         tx.status = TransactionStatus.PROCESSING
#         tx.save()

#         # TODO: gọi API before_payment
#         return Response({"message": "Before payment checked"}, status=status.HTTP_200_OK)


# class AfterPaymentView(APIView):
#     def post(self, request):
#         serializer = PaymentActionSerializer(data=request.data)
#         serializer.is_valid(raise_exception=True)

#         tx = get_object_or_404(MiniAppTransaction, id=serializer.validated_data['transaction_id'])

#         result = serializer.validated_data.get("result", {})
#         tx.response_data = result
#         tx.status = TransactionStatus.SUCCESS if result.get("status") == "success" else TransactionStatus.FAILED
#         tx.save()

#         # TODO: gọi API after_payment của miniapp

#         return Response({"message": "After payment handled", "status": tx.status}, status=status.HTTP_200_OK)
