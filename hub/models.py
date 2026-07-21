from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Track(models.Model):
    title = models.CharField(max_length=200)
    artist = models.CharField(max_length=200)
    genre = models.CharField(max_length=100)
    audio_file = models.FileField(upload_to="tracks/")

    def __str__(self):
        return self.title

class TodoItem(models.Model):
    title=models.CharField(max_length=200)
    detail=models.CharField(max_length=100,blank=True,null=True)
    is_complete=models.BooleanField(default=False)
    created_at=models.DateTimeField(auto_now_add=True)
    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name='todos')

    def __str__(self):
        return self.title


class Suggestion(models.Model):
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=300, blank=True)
    icon = models.CharField(max_length=10, default="💡")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title



class Memory(models.Model):
    COLOURS = [
        ('#FEF3C7', 'Amber'),
        ('#DBEAFE', 'Blue'),
        ('#D1FAE5', 'Green'),
        ('#EDE9FE', 'Lavender'),
        ('#FCE7F3', 'Blush'),
        ('#FFE4E1', 'Rose'),

    ]
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='memories')
    content =models.TextField()
    colour =models.CharField(max_length=10, default='#FEF3C7')
    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    ordering = ['_created_at']

def __str__(self):
    return f"{self.user.username} - {self.created_at:%Y-%m-%d}"

class Message(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='messages')
    content = models.TextField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)