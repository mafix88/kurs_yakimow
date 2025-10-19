from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from .models import Recipe
from .forms import RecipeForm, SearchForm

def home(request):
    """Главная страница с последними рецептами"""
    latest_recipes = Recipe.objects.all().order_by('-created_at')[:6]
    categories = dict(Recipe.CATEGORY_CHOICES)
    
    context = {
        'latest_recipes': latest_recipes,
        'categories': categories,
        'total_recipes': Recipe.objects.count(),
    }
    return render(request, 'recipes/recipe_list.html', context)

def recipe_list(request):
    """Список всех рецептов с поиском и фильтрацией"""
    recipes = Recipe.objects.all().order_by('-created_at')
    form = SearchForm(request.GET or None)
    
    if form.is_valid():
        query = form.cleaned_data.get('query')
        category = form.cleaned_data.get('category')
        
        if query:
            recipes = recipes.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(ingredients__icontains=query) |
                Q(category__icontains=query)
            )
        
        if category:
            recipes = recipes.filter(category=category)
    
    context = {
        'recipes': recipes,
        'form': form,
        'search_query': request.GET.get('query', ''),
        'selected_category': request.GET.get('category', ''),
    }
    return render(request, 'recipes/recipe_list.html', context)

def recipe_detail(request, pk):
    """Детальная страница рецепта"""
    recipe = get_object_or_404(Recipe, pk=pk)
    ingredients_list = recipe.get_ingredients_list()
    
    context = {
        'recipe': recipe,
        'ingredients_list': ingredients_list,
    }
    return render(request, 'recipes/recipe_detail.html', context)

def recipe_create(request):
    """Создание нового рецепта"""
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES)
        if form.is_valid():
            recipe = form.save()
            messages.success(request, f'Рецепт "{recipe.title}" успешно создан!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm()
    
    context = {'form': form, 'title': 'Добавить новый рецепт'}
    return render(request, 'recipes/recipe_form.html', context)

def recipe_update(request, pk):
    """Редактирование рецепта"""
    recipe = get_object_or_404(Recipe, pk=pk)
    
    if request.method == 'POST':
        form = RecipeForm(request.POST, request.FILES, instance=recipe)
        if form.is_valid():
            recipe = form.save()
            messages.success(request, f'Рецепт "{recipe.title}" успешно обновлен!')
            return redirect('recipe_detail', pk=recipe.pk)
    else:
        form = RecipeForm(instance=recipe)
    
    context = {'form': form, 'title': 'Редактировать рецепт', 'recipe': recipe}
    return render(request, 'recipes/recipe_form.html', context)

def recipe_delete(request, pk):
    """Удаление рецепта"""
    recipe = get_object_or_404(Recipe, pk=pk)
    
    if request.method == 'POST':
        recipe_title = recipe.title
        recipe.delete()
        messages.success(request, f'Рецепт "{recipe_title}" успешно удален!')
        return redirect('recipe_list')
    
    context = {'recipe': recipe}
    return render(request, 'recipes/recipe_confirm_delete.html', context)

def search_recipes(request):
    """Расширенный поиск рецептов"""
    form = SearchForm(request.GET or None)
    recipes = Recipe.objects.all()
    
    if form.is_valid():
        query = form.cleaned_data.get('query')
        category = form.cleaned_data.get('category')
        
        if query:
            recipes = recipes.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(ingredients__icontains=query)
            )
        
        if category:
            recipes = recipes.filter(category=category)
    
    context = {
        'recipes': recipes,
        'form': form,
        'search_query': request.GET.get('query', ''),
        'results_count': recipes.count(),
    }
    return render(request, 'recipes/search.html', context)