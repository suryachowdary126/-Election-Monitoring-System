from django.db import models


# ======================
# User Model
# ======================
class User(models.Model):

    ROLE_CHOICES = [
        ('Admin', 'Admin'),
        ('Citizen', 'Citizen'),
        ('Observer', 'Observer'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)

    def __str__(self):
        return self.name


# ======================
# Candidate Model
# ======================
class Candidate(models.Model):

    name = models.CharField(max_length=100)
    party = models.CharField(max_length=100)
    symbol = models.CharField(max_length=255)

    def __str__(self):
        return self.name


# ======================
# Vote Model
# ======================
class Vote(models.Model):
    voter = models.ForeignKey(User, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['voter'],
                name='one_vote_per_user'
            )
        ]

    def __str__(self):
        return self.voter.name