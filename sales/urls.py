from django.urls import path
from . import views
from .views import TelecallerListView
from .views import TelecallerRoleListView
from .views import TelecallerLeadListView
from .views import TelecallerLead1ListView
from .views import TopTelecallerListView
from .views import ReverseTelecallerListView
from .views import AppConfigView

app_name = "sales"
urlpatterns = [
               path("homepage/",views.simple_view), #just for example...
               path("telecallers/",views.telecallers),
               path("telecallers/<str:role>/",views.telecallers_role),
               path("<int:t_id>/leads/",views.telecaller_leads),
               path("<int:t_id>/lead/",views.telecaller_leads1),
               path("top-telecallers/",views.top_telecallers),
               path("<int:id>/reverse-telecallers/",views.reverse_telecallers),
               # OffSetPagination...
               path("telecallers-list/",TelecallerListView.as_view(),name="telecallers-list"),
               path("telecallers-role/<str:role>/",TelecallerRoleListView.as_view(),name="telecallers-role"),
               path("<int:t_id>/telecallers-leads/",TelecallerLeadListView.as_view(),name="telecallers-leads"),
               path("<int:t_id>/telecallers-lead/",TelecallerLead1ListView.as_view(),name="telecallers-lead"),
               path("top-telecallerslist/",TopTelecallerListView.as_view(),name="top-telecallerlist"),
               path("<int:id>/reverse-telecallerslist/",ReverseTelecallerListView.as_view(),name="reverse-telecallerlist"),
               #AppConfig...
               path("app-config/",AppConfigView.as_view(),name="app-config"),
               # path("index/",views.index,name="index"),
              ]


















