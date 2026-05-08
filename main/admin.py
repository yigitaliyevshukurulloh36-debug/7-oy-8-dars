from django.contrib import admin
from django.utils.safestring import mark_safe
from django.db import models
from django import forms
from django.shortcuts import render, redirect
from .models import Category, Ad, Author, AdMark, Comment, Rating, Notification

admin.site.site_header = "EloHub"
admin.site.site_title = "EloHub"

# ustoz buham ulangan tursaham ishlayaptiku jazzmin yoki boshqa narsalarga muammo qilmayapti.
# shuning uchun qoldirdim sababi yaxshi va sifatli turibdi !
admin.site.login_template = "admin/admin_login.html"
admin.site.logout_template = "admin/logaut.html"


class DiscountForm(forms.Form):

    percent = forms.IntegerField(
        label="Chegirma foizi",
        min_value=1,
        max_value=90
    )


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    exclude = ('user',)
    readonly_fields = ('edited',)
    formfield_overrides = {
        models.TextField: {
            'widget': forms.Textarea(attrs={
                'rows': 2,
                'cols': 80,
            })
        }
    }

@admin.register(Ad)
class AdAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'category', 'get_image', 'get_video', 'ha_yoq', 'make_chegrma')
    actions = ['apply_discount']
    list_display_links = ('name', )
    list_filter = ('category', )
    list_editable = ('category', 'price', )
    search_fields = ('category__name', 'name')
    inlines = [
        CommentInline
    ]
    # fields = (
    #     ('name', 'description'),
    #     ('image', 'video', 'price'),
    #     ('category', 'authors'),
    # )



    fieldsets = [
        (
            "1-Bo'lim",
            {
                'fields': ['name', 'description']
            }
        ),
        (
            "2-Bo'lim",
            {
                'fields': ['image', 'video', 'price']
            }
        ),
        (
            "3-Bo'lim",
            {
                'fields': ['category', 'authors'],
                'classes': ['collapse']
            }
        )
    ]


    @admin.display(description="Rasmi")
    def get_image(self, ad):
        if ad.image:
            return mark_safe(f'<img src="{ad.image.url}" width="100px" style="border-radius: 20px;">')
        else:
            return '-'


    @admin.display(description="Videosi")
    def get_video(self, ad):
        if ad.video:
            return mark_safe(f'<video src="{ad.video.url}" width="100px" style="border-radius: 20px;" controls></video>')
        else:
            return "-"

    @admin.display(boolean=True)
    def ha_yoq(self, ad):
        return True

    @admin.display(description="10% chegirma")
    def make_chegrma(self, ad):
        return ad.price - (ad.price / 100 * 10)

    @admin.action(description="Tanlangan e'lonlarga chegirma berish")
    def apply_discount(self, request, queryset):

        if 'apply' in request.POST:

            form = DiscountForm(request.POST)

            if form.is_valid():

                percent = form.cleaned_data['percent']

                for ad in queryset:

                    ad.price = ad.price - (ad.price / 100 * percent)

                    ad.save()

                self.message_user(
                    request,
                    f"{queryset.count()} ta e'longa {percent}% chegirma berildi 😎"
                )

                return redirect(request.get_full_path())

        else:

            form = DiscountForm()

        return render(request, 'admin/discount_form.html', {
            'ads': queryset,
            'form': form,
        })


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = ('id', 'name', 'ads_count')
    list_display_links = ('id', 'name')
    search_fields = ('name',)

    fieldsets = [
        (
            "Category ma'lumotlari",
            {
                'fields': ['name'],
                'classes': ['wide']
            }
        )
    ]

    @admin.display(description="E'lonlar soni")
    def ads_count(self, category):
        return category.ads.count()



@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):

    list_display = ('full_name', 'phone', 'telegram', 'email')
    list_display_links = ('full_name',)
    search_fields = ('full_name', 'phone', 'email')
    list_filter = ('address',)

    fieldsets = [
        (
            "Asosiy ma'lumotlar",
            {
                'fields': ['full_name', 'address'],
                'classes': ['wide']
            }
        ),

        (
            "Bog'lanish ma'lumotlari",
            {
                'fields': ['phone', 'telegram', 'email'],
                'classes': ['collapse']
            }
        )
    ]



@admin.register(AdMark)
class AdMarkAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'ad')
    list_display_links = ('id',)
    search_fields = ('user__username', 'ad__name')

    fieldsets = [
        (
            "Saqlangan e'lon",
            {
                'fields': ['user', 'ad'],
                'classes': ['wide']
            }
        )
    ]



@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'ad', 'value')
    list_display_links = ('id',)
    list_filter = ('value',)
    search_fields = ('user__username', 'ad__name')

    fieldsets = [
        (
            "Reyting ma'lumotlari",
            {
                'fields': ['user', 'ad', 'value'],
                'classes': ['wide']
            }
        )
    ]



@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):

    list_display = ('id', 'user', 'is_read', 'created')
    list_display_links = ('id',)
    list_filter = ('is_read', 'created')
    search_fields = ('text', 'user__username')
    readonly_fields = ('created',)

    fieldsets = [
        (
            "Xabar matni",
            {
                'fields': ['text'],
                'classes': ['wide']
            }
        ),

        (
            "Foydalanuvchi",
            {
                'fields': ['user'],
            }
        ),

        (
            "Holati",
            {
                'fields': ['is_read', 'created'],
                'classes': ['collapse']
            }
        )
    ]