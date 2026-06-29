from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings


def send_purchase_email_to_buyer(purchase):
    subject = f"✅ Order Confirmed — {purchase.listing.title} | Zero Brokerage"
    message = f"""
Hello {purchase.buyer.first_name or purchase.buyer.username},

Your purchase has been confirmed on Zero Brokerage!

📦 Item: {purchase.listing.title}
💰 Amount: ₹{purchase.amount}
💳 Payment: {purchase.get_payment_method_display()}
📍 Seller Location: {purchase.listing.location}
📞 Seller Contact: {purchase.listing.contact_number}
👤 Seller: {purchase.listing.seller.get_full_name() or purchase.listing.seller.username}

Please contact the seller to arrange pickup/delivery.

Thank you for shopping on Zero Brokerage — No commission, No hidden charges!

Team Zero Brokerage
"""
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [purchase.buyer.email],
        fail_silently=True,
    )


def send_sale_email_to_seller(purchase):
    subject = f"🎉 Your item sold — {purchase.listing.title} | Zero Brokerage"
    message = f"""
Hello {purchase.listing.seller.first_name or purchase.listing.seller.username},

Great news! Your item has been purchased on Zero Brokerage!

📦 Item: {purchase.listing.title}
💰 Amount: ₹{purchase.amount}
💳 Payment Method: {purchase.get_payment_method_display()}
👤 Buyer: {purchase.buyer.get_full_name() or purchase.buyer.username}
📧 Buyer Email: {purchase.buyer.email}
📞 Buyer Phone: {purchase.buyer.profile.phone if hasattr(purchase.buyer, 'profile') else 'N/A'}

Buyer Message: {purchase.buyer_message or 'None'}

Please contact the buyer to complete the transaction.

Zero Brokerage — We take 0% commission. Always.

Team Zero Brokerage
"""
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [purchase.listing.seller.email],
        fail_silently=True,
    )
