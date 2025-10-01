from django.urls import path
from .views import OpenMiniAppView, miniapp_list

urlpatterns = [
    path('open-miniapp/', OpenMiniAppView.as_view(), name='open_miniapp'),
    # path('create-payment/', CreatePaymentView.as_view(), name='create_payment'),
    # path('payment-action/', PaymentActionView.as_view(), name='payment_action'),
    path('', miniapp_list, name='miniapp_list'),
]