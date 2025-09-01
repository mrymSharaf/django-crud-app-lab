from django.db import models

# Create your models here.

class Vet(models.Model):
    vet_name= models.CharField(max_length=40)
    vet_clinic = models.CharField(max_length=80)
    
    class Meta:
        db_table = 'vet'
        
    def __str__(self):
        return self.vet_name


class Cats(models.Model):
    name = models.CharField(max_length=29)
    age = models.IntegerField()
    is_alive = models.BooleanField(default=True)
    vet = models.ForeignKey(Vet, on_delete=models.CASCADE, related_name='cats', null=True)
    
    class Meta:
        db_table = 'cats'
        
    def __str__(self):
        return f'name: {self.name} age:{self.age} alive:{self.is_alive}'