from django.db import models

class RenameTemplate(models.Model):
    name = models.CharField(max_length=100)
    pattern = models.CharField(
        max_length=255,
        help_text="Используйте {n} для номера файла, {ext} для расширения"
    )

    def __str__(self):
        return self.name