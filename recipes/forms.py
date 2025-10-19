from django import forms
from .models import Recipe

class RecipeForm(forms.ModelForm):
    class Meta:
        model = Recipe
        fields = [
            'title', 
            'description', 
            'ingredients', 
            'instructions', 
            'cooking_time',
            'servings',
            'category', 
            'difficulty', 
            'image'
        ]
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Введите название рецепта'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Краткое описание рецепта'
            }),
            'ingredients': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Каждый ингредиент с новой строки\nПример:\n- 200г муки\n- 2 яйца\n- 100мл молока'
            }),
            'instructions': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 8,
                'placeholder': 'Подробное описание шагов приготовления'
            }),
            'cooking_time': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
            'servings': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'difficulty': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Название рецепта',
            'description': 'Описание',
            'ingredients': 'Ингредиенты',
            'instructions': 'Инструкции по приготовлению',
            'cooking_time': 'Время приготовления (мин)',
            'servings': 'Количество порций',
            'category': 'Категория',
            'difficulty': 'Сложность',
            'image': 'Изображение блюда',
        }

class SearchForm(forms.Form):
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Поиск по названию, ингредиентам...',
            'style': 'width: 300px;'
        })
    )
    category = forms.ChoiceField(
        required=False,
        choices=[('', 'Все категории')] + Recipe.CATEGORY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )