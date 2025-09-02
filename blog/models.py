from django.db import models

# Create your models here.
class Odam(models.Model):
    name = models.CharField(("Ismi:"), max_length=50)
    def __str__(self):
        return self.name
    