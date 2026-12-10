from django.db import models

# Create your models here.

from course.models import Course

from accounts.models import User


class Module(models.Model):
    module_title = models.CharField(max_length=200)
    module_description = models.TextField(null=True)
    module_order = models.IntegerField(max_length=100,default=0)
    course_reference = models.ForeignKey(Course,on_delete=models.CASCADE,related_name="modules")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    # created_by = models.ForeignKey(User,on_delete=models.CASCADE,default=1)
    def __str__(self):
        return self.module_title

    def save(self,*args,**kwargs):
        last_item_objects = Module.objects.filter(course_reference=self.course_reference).last()

        if last_item_objects:
            self.module_order = last_item_objects.module_order + 1

        else:
            self.module_order = 1

        return super().save(*args,**kwargs)