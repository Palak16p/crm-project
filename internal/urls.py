from django.urls import path
from . import views
from .views import telecaller_edit

app_name="internal"
urlpatterns=[
             path("telecaller/<t_id>/edit/",views.telecaller_edit,name="telecaller_edit"),
             path("thanks/",views.thanks,name="thanks"), #optional
             # path("index/",views.index,name="index"),
            ]