from django.contrib import admin
from ImageUpload.models import *
# Register your models here.
admin.site.register(Photo)
admin.site.register(KeypointType)
admin.site.register(ObjectType)
admin.site.register(Object_Photo)
admin.site.register(KeypointCoardinate)