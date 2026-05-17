from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)
    info = models.TextField()

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Kurs'
        verbose_name_plural = 'Kurslar'


class Student(models.Model):
    first = models.CharField(max_length=50)
    last = models.CharField(max_length=50)
    age = models.PositiveIntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return f"{self.first} {self.last}"

    class Meta:
        verbose_name = 'Talaba'
        verbose_name_plural = 'Talabalar'