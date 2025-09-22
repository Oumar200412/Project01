from django.db import models

class Profile(models.Model):
    name = models.CharField(("الإسم"), max_length=50)
    passport = models.CharField(("رقم الجواز"), max_length=50)
    phone = models.CharField(("الهاتف"), max_length=50)
    email = models.EmailField(("البريد"), max_length=50)
    address = models.CharField(("عنوان"), max_length=50)
    
   

    class Meta:
        verbose_name = ("Profile")
        verbose_name_plural = ("Profiles")


    def __str__(self):
        return self.name
    

class Announcement(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    


class Service(models.Model):
    title = models.CharField(max_length=200)
    descriptions = models.TextField()

    def __str__(self):
        return self.title
    

class GalleryImage(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='gallery/')

    def __str__(self):
        return self.title
    


    


      






    




# Create your models here.



