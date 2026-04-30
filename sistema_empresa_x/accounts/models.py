from django.db import models

class Perfil(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatares/', null=True, blank=True)
    biografia = models.TextField(null=True, blank=True)

  
    class Meta:
        verbose_name = "Perfil"
        verbose_name_plural = "Perfiles"

   
    def __str__(self):
        return f"Perfil de {self.user}"