from django import forms
from .models import Listing, ListingImage, ListingVideo, Purchase


class ListingForm(forms.ModelForm):
    class Meta:
        model = Listing
        fields = ['title', 'description', 'category', 'price', 'condition', 'location', 'contact_number']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'What are you selling?'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 4, 'placeholder': 'Describe your item — condition, features, reason for selling...'}),
            'category': forms.Select(attrs={'class': 'form-input'}),
            'price': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '₹ Enter price'}),
            'condition': forms.Select(attrs={'class': 'form-input'}),
            'location': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'City / Area (e.g. Pune, Maharashtra)'}),
            'contact_number': forms.TextInput(attrs={'class': 'form-input', 'placeholder': '10-digit mobile number'}),
        }


class MultipleFileInput(forms.ClearableFileInput):
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = [single_file_clean(data, initial)]
        return result


class ListingImageForm(forms.Form):
    images = MultipleFileField(required=False, label='Upload Photos')


class ListingVideoForm(forms.Form):
    video = forms.FileField(required=False, label='Upload Video (optional)')


class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ['payment_method', 'buyer_message', 'upi_id']
        widgets = {
            'payment_method': forms.Select(attrs={'class': 'form-input'}),
            'buyer_message': forms.Textarea(attrs={'class': 'form-input', 'rows': 3,
                                                    'placeholder': 'Any message for seller? (optional)'}),
            'upi_id': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'yourname@upi (only for UPI)'}),
        }


class SearchForm(forms.Form):
    q = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'search-input',
        'placeholder': 'Search for cars, mobiles, furniture...'
    }))
    category = forms.CharField(required=False)
    min_price = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={
        'class': 'form-input', 'placeholder': 'Min ₹'
    }))
    max_price = forms.DecimalField(required=False, widget=forms.NumberInput(attrs={
        'class': 'form-input', 'placeholder': 'Max ₹'
    }))
