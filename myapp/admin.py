from django.contrib import admin
from .models import Profile, Tag, Post, Comment

admin.site.register(Profile)
# Register your models here. 
admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Tag)



