from django.urls import path
from . import views
app_name='myapp'
urlpatterns = [
    path('',views.index,name='index'),
    path('movie/<int:movie_id>',views.detail,name='detail'),
    path('add/',views.add_movie,name='add_movie'),
    path('update/<int:id>/',views.update,name='update'),
    path('movie/<int:id>/delete',views.delete,name='delete'),
]