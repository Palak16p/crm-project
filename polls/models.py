from django.db import models
from django.db.models import ForeignKey
from django.utils import timezone
import datetime
from django.contrib import admin

class Question(models.Model):
    question_text=models.CharField(max_length=200)
    pub_date=models.DateTimeField("date published")

    def __str__(self):
        return self.question_text

    @admin.display(
        boolean=True,
        ordering="pub_date",
        description="Published recently?"
    )
    def was_published_recently(self):
        now = timezone.now()
        return now-datetime.timedelta(days=1)<=self.pub_date<=now

    # def was_published_recently(self):
    #     return self.pub_date>=timezone.now()-datetime.timedelta(days=1)

class Choice(models.Model):
    question=ForeignKey(Question,on_delete=models.CASCADE)
    choice_text=models.CharField(max_length=200)
    votes=models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text

## Create some examples of model:

#Common field types:
# name = models.CharField(max_length=100)
# description = models.TextField()
# price = models.DecimalField(max_digits=10, decimal_places=2)
# created_at = models.DateTimeField(auto_now_add=True)
# is_active = models.BooleanField(default=True)
# image = models.ImageField(upload_to='images/')

#Relationships:
#One-to-many:
class Author(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    publications=models.CharField(max_length=100,default="Unknown")

    def __str__(self):
        return self.name

class Book(models.Model):
    author=models.ForeignKey(Author,on_delete=models.CASCADE) #One author → many books.
    title=models.CharField(max_length=100)
    pub_date=models.DateTimeField("date published")

    total_pages = models.IntegerField(default=0)
    publisher = models.CharField(max_length=100, blank=True)
    genre = models.CharField(max_length=50, blank=True)
    language = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.title























# author (left side) = field in the Book model.
# a (right side) = variable containing an Author object.

#Many-to-many:
# class Student(models.Model):
#     name=models.CharField(max_length=200)

# class Course(models.Model):
#     student=models.ManyToManyField(Student)
#     name=models.CharField(max_length=200) #Many students ↔ many courses

#One-to-one:
# class UserProfile(models.Model):
    # user=models.OneToOneField(User,on_delete=models.CASCADE)


#column type, which tells the database what kind of data to store (e.g. INTEGER, VARCHAR, TEXT).
# https://docs.djangoproject.com/en/6.0/topics/db/models
# class Person(models.Model):
#     first_name=models.CharField(max_length=200)
#     last_name=models.CharField(max_length=200)
#
# class Musician(models.Model):
#     first_name=models.CharField(max_length=200)
#     last_name=models.CharField(max_length=200)
#     instrument=models.CharField(max_length=200)
#
# class album(models.Model):
#     artist=models.ForeignKey(Person,on_delete=models.CASCADE)
#     name=models.CharField(max_length=200)
#     release_date=models.DateTimeField("date published")
#     num_stars=models.IntegerField(default=0)
#
# class Person(models.Model):
#     SHIRT_SIZES={
#         "S":"Small",
#         "M":"Medium",
#         "L":"Large"
#     }
#     name=models.CharField(max_length=200)
#     shirt_size=models.CharField(max_length=1,choices=SHIRT_SIZES)












