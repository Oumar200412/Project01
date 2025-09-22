from django.shortcuts import render 
from .models import Announcement, Service, Profile, GalleryImage
from .forms import ProfileForm 



def index(request):
    announcement = Announcement.objects.all()
    return render(request, 'embassy/index.html', {'announcement': announcement})




def home(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST)
        if form.is_valid():
            form.save()
            

    else:
        form = ProfileForm()
    return render(request, 'embassy/home.html', {'form': form})




def service(request):
    service = Service.objects.all()
    return render(request, 'embassy/service.html', {'service': service})


def gallery(request):
    images = GalleryImage.objects.all()
    return render(request, 'embassy/gallery.html',{'images': images})


def accueil(request):
    return render(request, 'embassy/accueil.html')





def visa(request):
    return render(request, 'embassy/visa.html')


def passport(request):
    return render(request, 'embassy/passport.html')


def consular(request):
    return render(request,'embassy/consular.html')





