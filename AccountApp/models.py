from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import (
    MinLengthValidator,
    RegexValidator
)
from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_past_date(value):
    if value >= timezone.now().date():
        raise ValidationError("La date de naissance doit être dans le passé.")


class User(AbstractUser):
    pass


class Doctor(User):
    license_number = models.CharField(
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)]
    )

    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir exactement 8 chiffres."
            )
        ]
    )

    specialties = models.ManyToManyField(
        'Specialty',
        related_name='doctors'
    )

    class Meta:
        verbose_name = 'Doctor'
        verbose_name_plural = 'Doctors'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.license_number}"


class Patient(User):
    national_id = models.CharField(
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="La CIN doit contenir exactement 8 chiffres."
            )
        ]
    )
    
    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r'^\d{8}$',
                message="Le numéro doit contenir exactement 8 chiffres."
            )
        ]
    )

    birth_date = models.DateField(
        validators=[validate_past_date]
    )

    class Meta:
        verbose_name = 'Patient'
        verbose_name_plural = 'Patients'
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.national_id}"


class Specialty(models.Model):

    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Specialty'
        verbose_name_plural = 'Specialties'
        ordering = ['name']

        def __str__(self):
            return self.name
