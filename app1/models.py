from django.db import models

# Create your models here.
class history(models.Model):
    user_id =  models.IntegerField()
    user_username = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.user_username}"