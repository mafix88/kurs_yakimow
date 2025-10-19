from django.db import models
from django.urls import reverse

class Recipe(models.Model):
    CATEGORY_CHOICES = [
        ('breakfast', 'Завтрак'),
        ('lunch', 'Обед'),
        ('dinner', 'Ужин'),
        ('dessert', 'Десерт'),
        ('drink', 'Напиток'),
        ('salad', 'Салат'),
        ('soup', 'Супы'),
        ('bakery', 'Выпечка'),
    ]
    
    DIFFICULTY_CHOICES = [
        ('easy', 'Легко'),
        ('medium', 'Средне'),
        ('hard', 'Сложно'),
    ]

    title = models.CharField(max_length=200, verbose_name="Название рецепта")
    description = models.TextField(verbose_name="Описание")
    ingredients = models.TextField(verbose_name="Ингредиенты", help_text="Каждый ингредиент с новой строки")
    instructions = models.TextField(verbose_name="Инструкции приготовления")
    cooking_time = models.PositiveIntegerField(verbose_name="Время приготовления (минут)")
    servings = models.PositiveIntegerField(verbose_name="Количество порций", default=1)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, verbose_name="Категория")
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, verbose_name="Сложность")
    image = models.ImageField(upload_to='recipes/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    class Meta:
        verbose_name = 'Рецепт'
        verbose_name_plural = 'Рецепты'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('recipe_detail', kwargs={'pk': self.pk})

    def get_ingredients_list(self):
        return self.ingredients.split('\n')