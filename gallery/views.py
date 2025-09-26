from django.shortcuts import render, get_object_or_404, redirect
from .models import Photo
from .forms import PhotoForm

def gallery_list(request):
    photos = Photo.objects.order_by('-created_at')
    return render(request, 'gallery/gallery_list.html', {'photos': photos})

def photo_detail(request, pk):
    photo = get_object_or_404(Photo, pk=pk)
    return render(request, 'gallery/photo_detail.html', {'photo': photo})

def photo_upload(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('gallery:list')
    else:
        form = PhotoForm()
    return render(request, 'gallery/photo_upload.html', {'form': form})
