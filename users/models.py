import datetime
from django.db import models

from super_app_be.model import BaseModel

class User(BaseModel):
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)

    class Meta:
        db_table = "Users"

    def __str__(self):
        return self.email
    
    def check_password(self, raw_password):
        from django.contrib.auth.hashers import check_password
        return check_password(raw_password, self.password)
    
class Token(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="tokens")
    access_token = models.CharField(max_length=512, null=True, blank=True)
    access_token_expires_at = models.DateTimeField(null=True, blank=True)
    refresh_token = models.CharField(max_length=512, null=True, blank=True)
    refresh_token_expires_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "Tokens"

    def is_access_token_valid(self):
        return (
            self.access_token
            and self.access_token_expires_at
            > datetime.datetime.now(datetime.timezone.utc)
        )

    def is_refresh_token_valid(self):
        return (
            self.refresh_token
            and self.refresh_token_expires_at
            > datetime.datetime.now(datetime.timezone.utc)
        )

    def __str__(self):
        return f"Token for {self.user.email}"