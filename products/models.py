from django.db import models

class Accident(models.Model):

    STATUS_CHOICES = [
        ('new', 'Нове'),
        ('processing', 'В обробці'),
        ('approved', 'Підтверджено'),
        ('rejected', 'Відхилено'),
    ]

    driver1_name = models.CharField("Водій 1", max_length=100)
    driver2_name = models.CharField("Водій 2", max_length=100)

    car1_number = models.CharField("Авто 1", max_length=20)
    car2_number = models.CharField("Авто 2", max_length=20)

    accident_date = models.DateField("Дата ДТП")
    accident_time = models.TimeField("Час ДТП")

    location = models.CharField("Місце ДТП", max_length=255)

    damage_description = models.TextField("Опис пошкоджень")

    status = models.CharField(
        "Статус",
        max_length=20, 
        choices=STATUS_CHOICES,
        default='new'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ДТП #{self.id}"