from django.db import models

class Company(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Position(models.Model):
    position = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['position']

    def __str__(self):
        return self.position

class Location(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)

    class Meta:
        ordering = ['state', 'city']
        constraints = [models.UniqueConstraint(fields=['city', 'state'], name='unique_location')]

    def __str__(self):
        return f'{self.city}, {self.state}'

class Season(models.Model):
    season = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['season']

    def __str__(self):
        return self.season

class Status(models.Model):
    status = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['status']

    def __str__(self):
        return self.status

class WorkMode(models.Model):
    mode = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['mode']

    def __str__(self):
        return self.mode

class Application(models.Model):
    company = models.ForeignKey(Company, on_delete=models.CASCADE)
    position = models.ForeignKey(Position, on_delete=models.CASCADE)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    season = models.ForeignKey(Season, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    mode = models.ForeignKey(WorkMode, on_delete=models.CASCADE)

    class Meta:
        ordering = ['-id']
        indexes = [
            models.Index(fields=['season', 'status'], name='report_ind'),
            models.Index(fields=['company'], name='company_ind'),
            models.Index(fields=['status'], name='status_ind')
        ]

    def __str__(self):
        return f'{self.company} - {self.position} - {self.season}'
