from django.db import models
from autoslug import AutoSlugField
from django.utils.text import slugify
from django.urls import reverse
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = AutoSlugField(populate_from="name", unique=True, null=True, default=None)

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.name)
            self.slug = f"{base_slug}"
        super().save(*args, **kwargs)


class Blog(models.Model):
    STATUS = (
        ("0", "Draft"),
        ("1", "PUBLISH"),
    )

    SECTION = (
        ("Recent", "Recent"),
        ("Publish", "Publish"),
        ("Trending", "Trending"),
    )

    title = models.CharField(max_length=100)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='blogs', null=True, blank=True)
    # keep a backup author name field to help with migration from the old CharField
    author_name = models.CharField(max_length=100, null=True, blank=True)
    image = models.ImageField(upload_to="images/")
    content = models.TextField()
    category = models.ForeignKey(Category, related_name="category", on_delete=models.CASCADE)
    blog_slug = AutoSlugField(populate_from="title", unique=True, null=True, default=None)
    date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=STATUS, max_length=10, default="0")
    section = models.CharField(choices=SECTION, max_length=100)
    Main_post = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"{self.title} ({self.category})"

    def get_absolute_url(self):
        return reverse('blog_detail', args=[self.blog_slug])
