from django.db import models

from django.contrib.auth.models import User

# Create your models here.
class department_table(models.Model):
    department=models.TextField()


class course_table(models.Model):
    department=models.ForeignKey(department_table,on_delete=models.CASCADE)
    course=models.TextField()
    sem=models.TextField()

class subject_table(models.Model):
    course=models.ForeignKey(course_table,on_delete=models.CASCADE)
    subject=models.TextField()


class student_table(models.Model):
    login=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.TextField()
    phone=models.BigIntegerField()
    pin=models.IntegerField()
    place=models.TextField()
    post=models.TextField()
    image=models.FileField()
    parentscontact=models.BigIntegerField()



class complaint_table(models.Model):
    student=models.ForeignKey(student_table,on_delete=models.CASCADE)
    complaint=models.TextField()
    reply=models.TextField()
    date=models.DateField()








