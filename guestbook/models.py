from django.db import models

class Guestbook(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    datetime_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name