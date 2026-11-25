from django.db import models

# Create your models here.

from accounts.models import User


class Course(models.Model):

    COURSE_LEVEL = (
                    ("Beginner","Beginner"),
                    ("Intermediate","Intermediate"),
                    ("Advanced","Advanced")
    )

    COURSE_STATUS = (
                    ("Drafted","Drafted"),
                    ("Published","Published"),
                    ("Archived","Archived")
    )

    course_title = models.CharField(max_length=200)
    short_description = models.CharField(max_length=200,null=True)
    detailed_description = models.TextField(blank=True,null=True)
    course_thumbnail = models.CharField(max_length=200,null=True)
    course_duration  = models.CharField(max_length=200,null=True)
    course_level = models.CharField(max_length=100,choices=COURSE_LEVEL,default="Beginner")
    course_status = models.CharField(max_length=100,choices=COURSE_STATUS,default="Drafted")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    trainer = models.ForeignKey(User,on_delete=models.CASCADE,related_name="courses")

    def __str__(self):
        return self.course_title