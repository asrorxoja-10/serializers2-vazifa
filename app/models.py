from django.db import models

class Course(models.Model):
    title = models.CharField(max_length=100, unique=True)
    author = models.CharField(max_length=100)

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=150)
    price = models.IntegerField()
    sale_price = models.IntegerField()
    year = models.IntegerField()
    created = models.DateTimeField(auto_now_add=True)
    secret_code = models.CharField(max_length=50)