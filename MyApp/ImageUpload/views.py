from django.shortcuts import render, redirect
from ImageUpload.models import Photo
from django.http import JsonResponse
import json
from PIL import Image
import io

# Create your views here.
def indexUpload(request):
    return render(request, 'index.html')

def getImage(request):
    # if request.method == "post":
        images = request.FILES.getlist('images')
        print(images)
        i = 0
        for image in images:
            try:
                image_bytes = image.read()
                img = Image.open(io.BytesIO(image_bytes))
                width, height = img.size
                image.seek(0)
                print(width)
                filename = f"{i}.jpg"
                photo = Photo(
                    imageWidth=width,
                    imegeLength=height
                )
              
                photo.imagePath.save(filename, image)  
                photo.save()
                i+=1  
            except Exception as e:
                print(e)
        return redirect('/UploadPage')

def photoList(request): 
     photos = Photo.objects.all()
     return render(request, 'photo/list.html', {'photos': photos}  )


def anootationShowImage(request):
    
    return render(request, "photo/anotation.html")


def getNextImage(request):
    photos = Photo.objects.all()
    urls = []
    for photo in photos:
         urls.append({
            "id": photo.id,
            "url": str(photo.imagePath)
         })
   
    data = {
          "data": urls
     }
    return JsonResponse(data)

def test(request):
    return render(request, 'photo/test.html')