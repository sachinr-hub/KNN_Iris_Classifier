from django.db import models

# Create your models here.

class IrisData(models.Model):
    sepal_length = models.FloatField()
    sepal_width = models.FloatField()
    petal_length = models.FloatField()
    petal_width = models.FloatField()
    prediction = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Prediction: {self.prediction} - Created: {self.created_at.strftime('%Y-%m-%d %H:%M')}"
