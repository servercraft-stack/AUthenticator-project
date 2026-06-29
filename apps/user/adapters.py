from allauth.account.adapter import DefaultAccountAdapter
from django.shortcuts import redirect
from apps.base.account_utils import set_user_otp, send_otp_email

class OTPAccountAdapter(DefaultAccountAdapter):
    def save_user(self, request, user, form, commit=True):
        user = super().save_user(request, user, form, commit=False)
        user.is_active = False
        user.otp_verified = False
        user.save()
        
        otp = set_user_otp(user)
        send_otp_email(user.id, otp, "email verification")
        return user

    def respond_user_signup(self, request, user):
        request.session['pre_verified_user_id'] = user.id
        return redirect('verify_signup_otp')