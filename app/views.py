from django.shortcuts import render
from django.http.response import HttpResponse
from django.http.request import HttpRequest

# Create your views here.

def index_view(request: HttpRequest)->HttpResponse:
    context={'houses':['Gryffindor', 'Slytherin', 'Ravenclaw', 'Hufflepuff']}
    return render(request, "index.html", context)

def house_page(request: HttpRequest, house)->HttpResponse:
    context={'houses':['Gryffindor', 'Slytherin', 'Ravenclaw', 'Hufflepuff'],
             'house': house,
             'Gryffindor':"Godric Gryffindor",
             'Slytherin':"Salazar Slytherin"
             }
    return render(request, "house.html", context)

