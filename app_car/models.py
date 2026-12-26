from django.db import models

class Car(models.Model):
    name = models.CharField(max_length=150, null=True, blank=True)
    text = models.TextField(null=True, blank=True)
    email = models.EmailField(null=True, blank=True)
    url = models.URLField(null=True, blank=True)
    integer =models.IntegerField(null=True, blank=True)
    positive = models.PositiveIntegerField(null=True, blank=True)
    float = models.FloatField(null=True, blank=True)
    decimal = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    date = models.DateField(null=True, blank=True)
    Time = models.TimeField(null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)
    boolean = models.BooleanField(default=False)
    File = models.FileField(null=True, blank=True)
    def __str__(self):
        return self.name
