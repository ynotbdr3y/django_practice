from django.db import models

class Member(models.Model):
  fname =models.CharField(max_length=30)
  lname =models.CharField(max_length=60)
  email = models.EmailField(max_length=70)
  passwd = models.CharField(max_length=12)
  age = models.IntegerField()

  def __str__(self):
    return self.fname + ' ' + self.lname