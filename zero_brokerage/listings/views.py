from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Listing, Category, Purchase, ListingImage, ListingVideo
from .forms import ListingForm, ListingImageForm, ListingVideoForm, PurchaseForm, SearchForm
from .email_utils import send_purchase_email_to_buyer, send_sale_email_to_seller


def home(request):
    form = SearchForm(request.GET)
    listings = Listing.objects.filter(is_active=True, is_sold=False).order_by('-created_at')
    categories = Category.objects.all()

    if form.is_valid():
        q = form.cleaned_data.get('q')
        category = form.cleaned_data.get('category')
        min_price = form.cleaned_data.get('min_price')
        max_price = form.cleaned_data.get('max_price')
        if q:
            listings = listings.filter(
                Q(title__icontains=q) | Q(description__icontains=q) | Q(location__icontains=q)
            )
        if category:
            listings = listings.filter(category__slug=category)
        if min_price:
            listings = listings.filter(price__gte=min_price)
        if max_price:
            listings = listings.filter(price__lte=max_price)

    selected_category = request.GET.get('category', '')
    return render(request, 'listings/home.html', {
        'listings': listings,
        'categories': categories,
        'form': form,
        'selected_category': selected_category,
    })


def listing_detail(request, pk):
    listing = get_object_or_404(Listing, pk=pk, is_active=True)
    listing.views += 1
    listing.save(update_fields=['views'])
    related = Listing.objects.filter(
        category=listing.category, is_active=True, is_sold=False
    ).exclude(pk=pk)[:4]
    return render(request, 'listings/detail.html', {
        'listing': listing,
        'related': related,
    })


@login_required
def create_listing(request):
    if request.method == 'POST':
        form = ListingForm(request.POST)
        image_form = ListingImageForm(request.POST, request.FILES)
        video_form = ListingVideoForm(request.POST, request.FILES)

        if form.is_valid():
            listing = form.save(commit=False)
            listing.seller = request.user
            listing.save()

            images = request.FILES.getlist('images')
            for i, img in enumerate(images):
                ListingImage.objects.create(
                    listing=listing,
                    image=img,
                    is_primary=(i == 0)
                )

            if 'video' in request.FILES:
                ListingVideo.objects.create(
                    listing=listing,
                    video=request.FILES['video']
                )

            messages.success(request, '🎉 Your listing is live! Buyers can now see it.')
            return redirect('listing_detail', pk=listing.pk)
    else:
        form = ListingForm()
        image_form = ListingImageForm()
        video_form = ListingVideoForm()

    return render(request, 'listings/create.html', {
        'form': form,
        'image_form': image_form,
        'video_form': video_form,
    })


@login_required
def buy_listing(request, pk):
    listing = get_object_or_404(Listing, pk=pk, is_active=True, is_sold=False)

    if listing.seller == request.user:
        messages.error(request, "You can't buy your own listing.")
        return redirect('listing_detail', pk=pk)

    if request.method == 'POST':
        form = PurchaseForm(request.POST)
        if form.is_valid():
            purchase = form.save(commit=False)
            purchase.buyer = request.user
            purchase.listing = listing
            purchase.amount = listing.price
            purchase.status = 'confirmed'
            purchase.save()

            listing.is_sold = True
            listing.save()

            # Send emails
            send_purchase_email_to_buyer(purchase)
            send_sale_email_to_seller(purchase)

            messages.success(request, f'✅ Purchase confirmed! Check your email for details. Contact seller at {listing.contact_number}')
            return redirect('purchase_success', pk=purchase.pk)
    else:
        form = PurchaseForm()

    return render(request, 'listings/buy.html', {
        'listing': listing,
        'form': form,
    })


@login_required
def purchase_success(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk, buyer=request.user)
    return render(request, 'listings/purchase_success.html', {'purchase': purchase})


@login_required
def dashboard(request):
    my_listings = Listing.objects.filter(seller=request.user).order_by('-created_at')
    my_purchases = Purchase.objects.filter(buyer=request.user).order_by('-created_at')
    return render(request, 'listings/dashboard.html', {
        'my_listings': my_listings,
        'my_purchases': my_purchases,
    })


@login_required
def delete_listing(request, pk):
    listing = get_object_or_404(Listing, pk=pk, seller=request.user)
    if request.method == 'POST':
        listing.is_active = False
        listing.save()
        messages.success(request, 'Listing removed successfully.')
    return redirect('dashboard')


@login_required
def mark_sold(request, pk):
    listing = get_object_or_404(Listing, pk=pk, seller=request.user)
    listing.is_sold = True
    listing.save()
    messages.success(request, f'"{listing.title}" marked as sold.')
    return redirect('dashboard')
