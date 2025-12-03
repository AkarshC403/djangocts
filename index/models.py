from django.db import models

class Students(models.Model):
    firstname=models.CharField(max_length=20)
    lastname=models.CharField(max_length=20)
    department=models.CharField(max_length=30)

    def __str__(self):
        return self.firstname + self.lastname


class Faculty(models.Model):
    firstname=models.CharField(max_length=20)
    lastname=models.CharField(max_length=20)
    department=models.CharField(max_length=20)

    def __str__(self):
        return self.firstname + self.lastname


