from .views import show_list_http , show_list_json , show_list_http_by_id , show_list_json_by_id
from django.urls import path 

urlpatterns = [
    path('list',show_list_http),
    path('list/<str:id>',show_list_http_by_id),
    path('json',show_list_json),
    path('json/<str:id>',show_list_json_by_id),
]