from django.db import models

# Create your models here.
from django.db import models

# Create your models here.

class Photo(models.Model):
    id          = models.AutoField(primary_key=True)
    imagePath   = models.ImageField(upload_to="images/")
    imageWidth  = models.IntegerField()
    imegeLength = models.IntegerField()


class ObjectType(models.Model):
    id    = models.IntegerField(primary_key=True)
    name  = models.CharField(max_length=100,unique=True)
    color = models.CharField()

class KeypointType(models.Model):
    name = models.CharField(max_length=30)
    objects_type = models.ForeignKey(
        ObjectType,
        on_delete=models.CASCADE
    )

class Object_Photo(models.Model):
    image_id = models.ForeignKey(Photo, on_delete=models.CASCADE)
    type_id  = models.ForeignKey(ObjectType,on_delete=models.CASCADE)
    bbox_x1  = models.IntegerField() 
    bbox_y1  = models.IntegerField() 
    bbox_x2  = models.IntegerField() 
    bbox_y2  = models.IntegerField() 

class KeypointCoardinate(models.Model):
    object_instance = models.ForeignKey(
        Object_Photo,
        on_delete=models.CASCADE,
        related_name='keypoints'
    )
    keypoint_type = models.ForeignKey(
        KeypointType,
        on_delete=models.CASCADE,
        related_name='coordinates'
    )
    
    # Координаты относительно всего изображения
    x = models.FloatField()
    y = models.FloatField()
    