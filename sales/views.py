from django.shortcuts import render
from rest_framework.generics import ListAPIView
from mypro import constants

from .models import Telecaller
from .models import LeadSourceConfig
from .models import SalesLead
from django.http import JsonResponse
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.permissions import AllowAny
from .serializers import TelecallerSerializer
from .serializers import SalesLeadSerializer
from django.db.models import Count


# Create your views here.

#Just exapmle for use of jsonresponse...
def simple_view(request):
    data={"messeage" : "Hello,World!"}
    return JsonResponse(data,safe=False)

#sales app models : views
def telecallers(request):
    data=list(
              Telecaller.objects.values(
                                        "id",
                                        "name",
                                        "role",
                                        "max_leads"
                                        )
              )
    return JsonResponse(data,safe=False)

def telecallers_role(request,role):
    data=list(
              Telecaller.objects.filter(role=role).values(
                                                          "id",
                                                          "name",
                                                          "role",
                                                          "max_leads",
                                                         )
             )
    return JsonResponse(data,safe=False)

def telecaller_leads(request,t_id):
    leads=SalesLead.objects.filter(
                                  telecaller_id=t_id
                                  )

    data=[]

    for lead in leads:
        data.append(
                    {
                     "lead_id":lead.id,
                     "telecaller_id":lead.telecaller.name,
                     "user":lead.user.username,
                     "max_leads":lead.telecaller.max_leads,
                    }
                   )
    return JsonResponse(data,safe=False)

@api_view(['GET'])
def telecaller_leads1(request,t_id):
    leads=SalesLead.objects.filter(
                                   telecaller_id=t_id
                                  )

    serializer=SalesLeadSerializer(leads,many=True)
    return Response(serializer.data)

# def top_telecallers(request):
#     data=list(
#               SalesLead.objects.all().values("telecaller__name").annotate(total=Count("telecaller")).order_by("-total")[:20]
#              )
#     return JsonResponse(data,safe=False)

def top_telecallers(request):
    data=list(
              Telecaller.objects.annotate(total_leads=Count("saleslead")).filter(total_leads__gte=3).values("id","name","total_leads")
             )
    return JsonResponse(data,safe=False)

def reverse_telecallers(request,id):
    t=Telecaller.objects.get(id=id)
    data=list(
              t.saleslead_set.values("id","telecaller__name","user")
             )
    return JsonResponse(data,safe=False)


# LimitOffSetPagination...
#DRF views endpoint...

class TelecallerListView(generics.ListAPIView):
    queryset = Telecaller.objects.all()
    serializer_class=TelecallerSerializer
    permission_classes=[AllowAny] #for without authentication...

class TelecallerRoleListView(generics.ListAPIView):
    serializer_class=TelecallerSerializer

    def get_queryset(self):
        role=self.kwargs["role"]
        return Telecaller.objects.filter(role=role)

class TelecallerLeadListView(generics.ListAPIView):
    serializer_class=SalesLeadSerializer

    def get_queryset(self):
        return SalesLead.objects.filter(
                                        telecaller_id=self.kwargs["t_id"]
                                       )

class TelecallerLead1ListView(generics.ListAPIView):
    serializer_class=SalesLeadSerializer

    def get_queryset(self):
        return SalesLead.objects.filter(
                                        telecaller_id=self.kwargs["t_id"]
                                       )

class TopTelecallerListView(generics.ListAPIView):
    serializer_class=TelecallerSerializer

    def get_queryset(self):
        return Telecaller.objects.annotate(total_leads=Count("saleslead")).filter(total_leads__gte=3) #if I use .values() then return a keyerror-role(in serializer).

class ReverseTelecallerListView(generics.ListAPIView):
    serializer_class=SalesLeadSerializer

    def get_queryset(self):
        return SalesLead.objects.filter(
                                        telecaller_id=self.kwargs["id"]
                                       )

class AppConfigView(APIView):
    # permission_classes=[IsAuthenticated] # For private API
    permission_classes=[AllowAny] # For public API

    def get(self,request):
    #     return Response(
    #                      {
    #                      "app_name":"Sales",
    #                      "version":"1.0.0"
    #                      }
    #                     ) # For private API

        return Response(
                        {
                         "app_name":"sales",
                         # "status":"ok",
                        }
                       ) # For public API


#custom constants...

# def index(request):
    # context={
    #          "SITE_NAME":constants.SITE_NAME,
    #          "SITE_DESCRIPTION":constants.SITE_DESCRIPTION,
    #          "COPYRIGHT_YEAR":constants.COPYRIGHT_YEAR,
    #         }
    # return render(request,"internal/index.html")

#
# def index(request):
#     return render(request,"internal/index.html")

from django.conf import settings

print(settings.SITE_NAME)
print(settings.SITE_DESCRIPTION)
print(settings.COPYRIGHT_YEAR)



































