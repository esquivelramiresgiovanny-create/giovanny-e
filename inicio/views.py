from django.shortcuts import render

def index(request):
    menu = [
        {"nombre": "Taco de Pastor", "descripcion": "Carne al pastor, piña, cebolla y cilantro", "precio": 22, "categoria": "Tacos", "emoji": "🌮"},
        {"nombre": "Taco de Suadero", "descripcion": "Suadero doradito con salsa verde", "precio": 25, "categoria": "Tacos", "emoji": "🌮"},
        {"nombre": "Taco de Bistec", "descripcion": "Bistec asado, nopales y queso", "precio": 28, "categoria": "Tacos", "emoji": "🌮"},
        {"nombre": "Agua de Horchata", "descripcion": "Vaso de 500ml, bien fría", "precio": 20, "categoria": "Bebidas", "emoji": "🥤"},
        {"nombre": "Agua de Jamaica", "descripcion": "Vaso de 500ml, natural", "precio": 20, "categoria": "Bebidas", "emoji": "🧃"},
        {"nombre": "Refresco", "descripcion": "Coca, Sprite o Fanta 600ml", "precio": 25, "categoria": "Bebidas", "emoji": "🥫"},
        {"nombre": "Flan Napolitano", "descripcion": "Con caramelo y cajeta", "precio": 30, "categoria": "Postres", "emoji": "🍮"},
        {"nombre": "Arroz con Leche", "descripcion": "Con canela y pasas", "precio": 25, "categoria": "Postres", "emoji": "🍚"},
    ]
    return render(request, 'inicio/index.html', {'menu': menu})