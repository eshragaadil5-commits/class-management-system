from django.db import models

# Create your models here.
class Assignments(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    due_date = models.DateField()
    

    def __str__(self):
        return self.title