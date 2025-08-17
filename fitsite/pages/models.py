from django.db import models

class Coach(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=200, blank=True)
    bio = models.TextField(blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    image = models.CharField(max_length=200, blank=True, help_text="Image URL or path")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
