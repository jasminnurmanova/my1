from django.db import models

class Category(models.Model):
    type = models.CharField(max_length=30)

    def __str__(self):
        return self.type

class Markazlar(models.Model):
    name = models.CharField(max_length=200)
    desc = models.TextField()
    created_at = models.DateField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    location = models.CharField(max_length=200)
    image = models.ImageField(upload_to='markazlar_images/', blank=True, null=True)

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateField()
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    markaz = models.ForeignKey(Markazlar, on_delete=models.CASCADE, related_name='courses')
    image = models.ImageField(upload_to='course_images/', blank=True, null=True)
    duration_weeks = models.PositiveIntegerField(default=4)  # длительность курса

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=200)
    bio = models.TextField()
    photo = models.ImageField(upload_to='teacher_photos/', blank=True, null=True)
    courses = models.ManyToManyField(Course, related_name='teachers')
    markaz = models.ForeignKey(Markazlar, on_delete=models.CASCADE, related_name='teachers')
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)

    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length=200)
    birth_date = models.DateField(blank=True, null=True)
    photo = models.ImageField(upload_to='student_photos/', blank=True, null=True)
    courses = models.ManyToManyField(Course, related_name='students')
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    markaz = models.ForeignKey(Markazlar, on_delete=models.CASCADE, related_name='students')

    def __str__(self):
        return self.name
