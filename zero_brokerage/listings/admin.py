from django.contrib import admin
from .models import Category, Listing, ListingImage, ListingVideo, Purchase


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'slug']
    prepopulated_fields = {'slug': ('name',)}


class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 1


class ListingVideoInline(admin.TabularInline):
    model = ListingVideo
    extra = 0


@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = ['title', 'seller', 'category', 'price', 'condition', 'is_active', 'is_sold', 'views', 'created_at']
    list_filter = ['category', 'condition', 'is_active', 'is_sold']
    search_fields = ['title', 'description', 'seller__username', 'location']
    inlines = [ListingImageInline, ListingVideoInline]
    readonly_fields = ['views', 'created_at', 'updated_at']
    list_editable = ['is_active', 'is_sold']


@admin.register(Purchase)
class PurchaseAdmin(admin.ModelAdmin):
    list_display = ['buyer', 'listing', 'amount', 'payment_method', 'status', 'created_at']
    list_filter = ['status', 'payment_method']
    search_fields = ['buyer__username', 'listing__title']
    list_editable = ['status']
