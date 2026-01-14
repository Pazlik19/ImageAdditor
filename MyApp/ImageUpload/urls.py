from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from ImageUpload.views import *
urlpatterns = [
    path('UploadPage/', indexUpload ),
    path('UploadPage/getImage/', getImage ),
    path('photoList', photoList),
    path('anotation', anootationShowImage ),
    path('getNextImage', getNextImage),
    path('test', test)
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
