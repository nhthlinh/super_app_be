from django.db import models
from super_app_be.model import BaseModel

# FE gửi mini_app_key + action và thông tin
# Các dạng action:
# open_mini_app: mở mini app, mình tạo token và gửi cho fe mở webview
# create_payment: tạo payment với thông tin do fe gửi lên + token để xác thực và trả về payment_url + qr code
# before_payment: gọi trước khi thanh toán, có thể để check số dư, xác thực với be của mini app xem thông tin đơn hàng còn đúng, đơn còn hạn thanh toán không 
# after_payment: gọi sau khi thanh toán thành công, để be của mini app xác nhận đơn hàng đã được thanh toán


class APIAction(models.TextChoices):
    OPEN_MINIAPP = 'OPEN_MINIAPP', 'Open Mini App'
    CREATE_PAYMENT = 'CREATE_PAYMENT', 'Create Payment'
    BEFORE_PAYMENT = 'BEFORE_PAYMENT', 'Before Payment'
    AFTER_PAYMENT = 'AFTER_PAYMENT', 'After Payment'

class TransactionStatus(models.TextChoices): 
    PENDING = 'pending','Pending'
    PROCESSING = 'processing','Processing'  # khi gọi mini-app/xBank
    SUCCESS = 'success','Success'
    FAILED = 'failed','Failed'
    CANCELLED = 'cancelled','Cancelled'
    TIMEOUT = 'timeout','Timeout'


class MiniApp(BaseModel):
    name = models.CharField(max_length=100)
    icon = models.URLField()
    description = models.TextField()    
    miniapp_key = models.CharField(max_length=64, unique=True)  # dùng để xác thực request
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "Miniapp"

    def __str__(self):
        return self.name

class MiniAppAPI(BaseModel):
    mini_app = models.ForeignKey(MiniApp, on_delete=models.CASCADE, related_name='apis')
    action = models.CharField(max_length=50, choices=APIAction.choices)       # tên action, ví dụ: "create_order"
    method = models.CharField(max_length=10)     # GET, POST
    url = models.URLField()
    input = models.JSONField()   # định nghĩa input, ví dụ: {"amount": "float", "currency": "string"}
    requires_auth = models.BooleanField(default=True)

    class Meta:
        db_table = "Miniappapi"

    def __str__(self):
        return f"{self.mini_app.name} - {self.action}"
    
class MiniAppTransaction(BaseModel):
    mini_app = models.ForeignKey(MiniApp, on_delete=models.CASCADE)
    user = models.ForeignKey('users.User', on_delete=models.CASCADE)
    action = models.CharField(max_length=50, choices=APIAction.choices)  # ví dụ: "before_pay", "after_pay"
    transaction_id = models.CharField(max_length=64, null=True, blank=True)
    miniapp_transaction_id = models.CharField(max_length=64, null=True, blank=True)
    request_data = models.JSONField()
    response_data = models.JSONField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=TransactionStatus.choices)

    def __str__(self):
        return f"{self.user} - {self.mini_app} - {self.action}"

