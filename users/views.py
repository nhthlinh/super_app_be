import datetime
from rest_framework.decorators import api_view
from rest_framework import status
from django.contrib.auth.hashers import make_password
from rest_framework_simplejwt.tokens import RefreshToken

from super_app_be.response import BaseResponse
from users.serializer import LoginInputSerializer, RegisterInputSerializer, UserOutputSerializer

from .models import User, Token

from rest_framework_simplejwt.tokens import RefreshToken, TokenError

@api_view(["POST"])
def register_view(request):
    serializer = RegisterInputSerializer(data=request.data)
    print(serializer)
    if not serializer.is_valid():
        return BaseResponse.error_response(serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)

    # Lấy dữ liệu đã validate
    validated_data = serializer.validated_data

    # 1. Kiểm tra email đã tồn tại chưa
    if User.objects.filter(email=validated_data["email"]).exists():
        return BaseResponse.error_response(
            {"email": "Email already registered"},
            status_code=status.HTTP_400_BAD_REQUEST
        )

    # 2. Tạo user mới
    user = User.objects.create(
        email=validated_data["email"],
        password=make_password(validated_data["password"]),  # mã hoá password
        first_name=validated_data["first_name"],
        last_name=validated_data["last_name"],
    )

    # 3. Sinh JWT token
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)

    Token.objects.create(
        user=user,
        access_token=access_token,
        access_token_expires_at=datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15),
        refresh_token=str(refresh),
        refresh_token_expires_at=datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=7),
    )

    # 4. Chuẩn bị data output
    output_data = {
        "uuid": user.uuid,
        "email": user.email,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "token": access_token,
        "refresh": str(refresh),
    }

    output_serializer = UserOutputSerializer(output_data)

    return BaseResponse.success_response(output_serializer.data)


@api_view(["POST"])
def login_view(request):

    serializer = LoginInputSerializer(data=request.data)
    if not serializer.is_valid():
        return BaseResponse.error_response(serializer.errors, status_code=status.HTTP_400_BAD_REQUEST)

    validated_data = serializer.validated_data

    # 1. Xác thực user
    user = User.objects.filter(email=validated_data["email"]).first()
    if not user or not user.check_password(validated_data["password"]):
        return BaseResponse.error_response({"detail": "Invalid email or password"}, status_code=status.HTTP_401_UNAUTHORIZED)
    
    # Lấy user tokens
    user_tokens = Token.objects.filter(user=user).first()

    if user_tokens:
        # Trả về khi còn xài được cả 2
        if (
            user_tokens.is_access_token_valid()
            and user_tokens.is_refresh_token_valid()
        ):
            return BaseResponse.success_response(
                {
                    "uuid": user.uuid,
                    "email": user.email,
                    "firstName": user.first_name,
                    "lastName": user.last_name,
                    "accessToken": str(user_tokens.access_token),
                    "refreshToken": str(user_tokens.refresh_token),
                },
                status.HTTP_200_OK,
            )

        # Trả về khi chỉ còn xài được refresh và tạo mới access token
        if user_tokens.is_refresh_token_valid():
            new_access = RefreshToken(user_tokens.refresh_token).access_token
            access_token = str(new_access)
            user_tokens.access_token = access_token
            user_tokens.access_token_expires_at = datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(minutes=15)
            user_tokens.save()
            return BaseResponse.success_response(
                {
                    "uuid": user.uuid,
                    "email": user.email,
                    "firstName": user.first_name,
                    "lastName": user.last_name,
                    "accessToken": str(user_tokens.access_token),
                    "refreshToken": str(user_tokens.refresh_token),
                },
                status.HTTP_200_OK,
            )

    # 2. Sinh JWT token
    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)

    if user_tokens:
        user_tokens.access_token = access_token
        user_tokens.refresh_token = str(refresh)
        user_tokens.access_token_expires_at = datetime.datetime.now(
            datetime.timezone.utc
        ) + datetime.timedelta(minutes=15)
        user_tokens.refresh_token_expires_at = datetime.datetime.now(
            datetime.timezone.utc
        ) + datetime.timedelta(days=7)
        user_tokens.save()
    else:
        Token.objects.create(
            user=user,
            access_token=access_token,
            access_token_expires_at=datetime.datetime.now(datetime.timezone.utc)
            + datetime.timedelta(minutes=15),
            refresh_token=str(refresh), 
            refresh_token_expires_at=datetime.datetime.now(datetime.timezone.utc)
            + datetime.timedelta(days=7),
        )


    # 3. Chuẩn bị data output
    output_data = {
        "uuid": user.uuid,
        "email": user.email,
        "firstName": user.first_name, 
        "lastName": user.last_name,
        "accessToken": access_token,
        "refreshToken": str(refresh),
    }

    output_serializer = UserOutputSerializer(output_data)

    return BaseResponse.success_response(output_serializer.data)

@api_view(["POST"])
def refresh_token_view(request):
    refresh_token = request.data.get("refresh")
    if not refresh_token:
        return BaseResponse.error_response(
            {"detail": "Refresh token is required"},
            status_code=status.HTTP_400_BAD_REQUEST
        )
    
    try:
        refresh = RefreshToken(refresh_token)
        payload = {"user_id": refresh.payload["user_id"]}

        user = User.objects.get(id=payload["user_id"])
        if not user:
            return BaseResponse.error_response(
                {"detail": "User not found"},
                status_code=status.HTTP_404_NOT_FOUND
            )
        
        user_tokens = Token.objects.filter(user=user).first()
        if refresh_token == user_tokens.refresh_token:
            # Refresh token hết hạn
            if not user_tokens.is_refresh_token_valid():
                return BaseResponse.error_response(
                    {"detail": "Refresh token expired"},
                    status_code=status.HTTP_401_UNAUTHORIZED
                )
            # Access token vẫn còn hạn
            if user_tokens.is_access_token_valid():
                return BaseResponse.success_response(
                    {
                        "uuid": user.uuid,
                        "email": user.email,
                        "firstName": user.first_name,
                        "lastName": user.last_name,
                        "accessToken": user_tokens.access_token,
                        "refreshToken": user_tokens.refresh_token,
                    }
                )
            # Access token hết hạn, tạo mới access token
            new_access_token = str(refresh.access_token)
            user_tokens.access_token = new_access_token
            user_tokens.access_token_expires_at = datetime.datetime.now(
                datetime.timezone.utc
            ) + datetime.timedelta(minutes=15)
            user_tokens.save()

    except TokenError:
        return BaseResponse.error_response(
            {"detail": "Invalid refresh token"},
            status_code=status.HTTP_401_UNAUTHORIZED
        )

   
    return BaseResponse.success_response(
        {
            "uuid": user.uuid,
            "email": user.email,
            "firstName": user.first_name,
            "lastName": user.last_name,
            "accessToken": new_access_token,
            "refreshToken": refresh_token,
        }
    )