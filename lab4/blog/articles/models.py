# articles/models.py
from django.db import models
from django.contrib.auth.models import User


class Article(models.Model):
    """
    Модель статьи блога.
    """
    title = models.CharField("Заголовок", max_length=200)
    author = models.ForeignKey(
        User,
        verbose_name="Автор",
        on_delete=models.CASCADE,
    )
    text = models.TextField("Текст статьи")
    created_at = models.DateField("Дата создания", auto_now_add=True)

    def __str__(self):
        # Как статья будет отображаться в админке и списках
        return f"{self.author.username}: {self.title}"

    def short_text(self):
        """
        Короткий фрагмент текста для списка статей.
        """
        if len(self.text) > 140:
            return self.text[:140] + "..."
        return self.text

    short_text.short_description = "Фрагмент"
