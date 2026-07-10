from django.contrib import admin

from FBVSSERVER.models import CustomUser, Vote, Student, Election, Post, Contestant

# Register your models here.
admin.site.register(CustomUser)
admin.site.register(Vote)
admin.site.register(Student)
admin.site.register(Election)
admin.site.register(Post)
admin.site.register(Contestant)
