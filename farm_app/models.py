from django.db import models

class FarmPlot(models.Model):
    name = models.CharField(max_length=100)
    crop_type = models.CharField(max_length=100, default="Wheat") # New field
    boundary_geojson = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class LeafScan(models.Model):
    farm = models.ForeignKey('FarmPlot', on_delete=models.CASCADE, related_name='scans')
    image = models.ImageField(upload_to='leaf_scans/%Y/%m/%d/')
    diagnosis = models.CharField(max_length=255, blank=True)
    confidence = models.FloatField(default=0.0)
    recommendation = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Scan for {self.farm.name} - {self.diagnosis}"