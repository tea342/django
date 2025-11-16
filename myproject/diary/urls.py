from django.urls import path
from . import views

app_name= "diary"
urlpatterns = [
    path("", views.index, name="index"), ##日記アプリのトップページ
    path("page/create/", views.page_create, name="page_create"),
]