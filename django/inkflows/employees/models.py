from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),]

    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, default='M')
    patronymic = models.CharField(max_length=150, blank=True)
    employee_image = models.ImageField(upload_to='employee_images', blank=True)
    skills = models.CharField(max_length=300, blank=True, help_text='Навыки через запятую')
    skill_level = models.PositiveSmallIntegerField(default=1, help_text='От 1 до 10')
    description = models.TextField(blank=True)

    def __str__(self):
        return f'{self.user.first_name} {self.user.last_name}'


class EmployeeImage(models.Model):
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='employee_images/')
    order = models.PositiveIntegerField(default=0, help_text="Порядковый номер")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Фото {self.order} для {self.employee}"