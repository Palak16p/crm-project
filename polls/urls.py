from django.urls import path
from . import views

app_name = 'polls'
urlpatterns=[
            path("",views.IndexView.as_view(),name="index"),
            path("<int:pk>/",views.DetailView.as_view(),name="detail"),
            path("<int:pk>/results/",views.ResultView.as_view(),name="results"),
            path("<int:question_id>/vote/",views.vote,name="vote"),
            path("authors/", views.AuthorListView.as_view(), name="authors"),
            path("authors/<int:pk>/",views.AuthorDetailView.as_view(),name="author-detail"),
            path("form/",views.get_form,name="form"),
            path("contact/",views.get_name,name="get_name"),
            path("name/",views.AuthorCreateView.as_view(),name="name"),
            path("name/<int:pk>/edit/",views.edit_author,name="author-edit"),
            # path("name/<int:pk>/",views.AuthorDetailView.as_view(),name="author-detail"),
            path("thanks/",views.thanks,name="thanks"),
           ]
