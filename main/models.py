from django.db import models
from django.core.validators import FileExtensionValidator, MinValueValidator, MaxValueValidator
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=200, unique=True, verbose_name="Nomi")

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk:{self.pk}. Name:{self.name}"

    class Meta:
        verbose_name = "Bo'lim "
        verbose_name_plural = "Bo'limlar"


class Author(models.Model):
    full_name = models.CharField(max_length=255, unique=True, verbose_name="To'liq ism")
    address = models.CharField(max_length=255, null=True, blank=True, verbose_name="Manzil 📍")

    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="TEL ☎️")
    telegram = models.CharField(max_length=100, blank=True, null=True ,verbose_name="Telegram ✈️")
    email = models.EmailField(blank=True, null=True, verbose_name="Email 📧")

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = 'Muallif '
        verbose_name_plural = 'Mualliflar'


class Ad(models.Model):
    name = models.CharField(max_length=255, verbose_name="Nomi")
    description = models.TextField(blank=True, null=True, verbose_name="Haqida")
    price = models.DecimalField(max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0)], verbose_name="Narx")
    image = models.ImageField(upload_to='images/', null=True, blank=True, verbose_name="Rasm")
    video = models.FileField(upload_to='videos/', null=True, blank=True, verbose_name="Video",
                             validators=[FileExtensionValidator(['mp4', 'avi', 'mov'])])
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='ads', verbose_name="Bo'limlar")
    authors = models.ManyToManyField(Author, related_name='ads', verbose_name="Mualliflar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqt")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqt")

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk:{self.pk}. Name:{self.name}"

    class Meta:
        ordering = ('-created_at',)
        verbose_name = "E'lon"
        verbose_name_plural = "E'lonlar"


class Comment(models.Model):
    text = models.TextField(max_length=500, verbose_name="matn")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='ad_comments', verbose_name="E'lon")
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name="Foydalanuvchi")
    edited = models.BooleanField(default=False, verbose_name="Tahrirlangan")
    likes = models.ManyToManyField(User, related_name='liked_comments', blank=True, verbose_name="Yoqtirishlar")

    @property
    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return f"{self.user.username if self.user else 'Anonim'} - {self.ad.name}"

    def __repr__(self):
        return f"Pk:{self.pk}. Name:{self.text}"

    def save(self, *args, **kwargs):
        if self.pk:
            old = Comment.objects.get(pk=self.pk)
            if old.text !=self.text:
                self.edited = True
        super().save(*args, **kwargs)


    class Meta:
        verbose_name = "Fikr "
        verbose_name_plural = "Fikrlar"


class AdMark(models.Model):
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='ad_marks', verbose_name="E'lon")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='my_ad_marks', verbose_name="Foydalanuvchi")

    class Meta:
        unique_together = ('ad', 'user')
        verbose_name = "Tanlangan"
        verbose_name_plural = "Tanlanganlar"

    def __str__(self):
        return f"{self.user.username} -> {self.ad.name}"


class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    ad = models.ForeignKey(Ad, on_delete=models.CASCADE, related_name='ratings', verbose_name="E'lon")
    value = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)],
        verbose_name="Baho"
    )

    class Meta:
        unique_together = ('user', 'ad')
        verbose_name = "Reyting"
        verbose_name_plural = "Reytinglar"

    def __str__(self):
        return f"{self.user} - {self.ad} - {self.value}"

class Notification(models.Model):
    text = models.CharField(max_length=300, verbose_name="Matn")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Foydalanuvchi")
    is_read = models.BooleanField(default=False, verbose_name="O'qilgan")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaxt")

    def __str__(self):
        return self.text

    class Meta:
        verbose_name = "Bildirishnoma "
        verbose_name_plural = "Bildirishnomalar"