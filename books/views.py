from django.shortcuts import render
from django.http.response import HttpResponse , JsonResponse
# Create your views here.

def show_list_http(request):
    library_books = '1. title : war , auther : hitler - 2. title : benz , auther : mercedes'
    return HttpResponse(library_books)


def show_list_http_by_id(request,id):
    if id == '1':
        return HttpResponse('title : war , auther : hitler')
    elif id == '2':
        return HttpResponse('title : benz , auther : mercedes')


def show_list_json(request):
    library_books = [
        {
            'title' : 'war',
            'auther' : 'hitler'
        },
        {
           'title' : 'benz',
           'auther' : 'mercedes' 
        }
    ]
    return JsonResponse(library_books,safe=False)


def show_list_json_by_id(request,id):
    
    library_books = [
        {
            'title' : 'war',
            'auther' : 'hitler'
        },
        {
           'title' : 'benz',
           'auther' : 'mercedes' 
        }
    ]

    if id == '1':
        return JsonResponse(library_books[0],safe=False)
    elif id == '2':
        return JsonResponse(library_books[1],safe=False)
    else :
        # return JsonResponse({'error': 'کتاب پیدا نشد'}, status=404)
        return HttpResponse('404 : the book not found')