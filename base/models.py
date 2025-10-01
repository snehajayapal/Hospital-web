from django.db import models

# Create your models here.
class DiseaseCategory(models.Model):
    category = models.CharField(max_length=100)  # e.g., "Cardiology", "Neurology"

    def __str__(self):
        return self.category
    
class Patient(models.Model):
    id = models.AutoField(primary_key=True)

    name=models.CharField(max_length=20)
    age=models.IntegerField()
    gender=models.CharField(max_length=10)
    address=models.CharField(max_length=100)
    contact=models.CharField(max_length=15)
    consulting=models.CharField(max_length=20)
    
    disease_category = models.ForeignKey(DiseaseCategory, on_delete=models.CASCADE)
    disease_details = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to='patient_images', null=True, blank=True)
  
    is_deleted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name