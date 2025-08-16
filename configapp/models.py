from django.db import models

class Viloyat(models.Model):
    name = models.CharField(max_length=100)
    hokimi = models.CharField(max_length=100)
    aholisi = models.IntegerField()

    def __str__(self):
        return self.name

class Tuman(models.Model):
    name = models.CharField(max_length=100)
    viloyat = models.ForeignKey(Viloyat, related_name='tumans', on_delete=models.CASCADE)
    hokimi = models.CharField(max_length=100)
    aholisi = models.IntegerField()

    def __str__(self):
        return self.name

class Qishloq(models.Model):
    name = models.CharField(max_length=100)
    tuman = models.ForeignKey(Tuman, related_name='qishloqs', on_delete=models.CASCADE)

    manzili = models.CharField(max_length=255, blank=True, null=True)
    mahalla_soni = models.IntegerField()
    population = models.IntegerField()

    def __str__(self):
        return self.name
