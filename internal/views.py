from mypro import constants
from django.shortcuts import get_object_or_404,render,redirect
from sales.views import Telecaller

# Create your views here.

def telecaller_edit(request,t_id):
    telecaller=get_object_or_404(Telecaller,id=t_id)

    if request.method=="POST":
        # print(settings.MAX_LEADS_LIMIT)
        # max_leads=int(request.POST.get("max_leads")) #for MAX_LEADS_LIMIT=100

        # if max_leads>constants.MAX_LEADS_LIMIT: #for MAX_LEADS_LIMIT=100
        #     max_leads=constants.MAX_LEADS_LIMIT #for MAX_LEADS_LIMIT=100

        # telecaller.max_leads=max_leads #for MAX_LEADS_LIMIT=100
        telecaller.max_leads=request.POST.get("max_leads")
        telecaller.save()
        return redirect("internal:thanks")

    return render(request,"internal/telecaller_edit.html",{"telecaller":telecaller})

#this optional according to an actual task...
def thanks(request):
    return render(request,"internal/thanks.html")

# def index(request):
#     context={
#              "site_name":settings.SITE_NAME,
#              "site_description":settings.SITE_DESCRIPTION,
#              "copyright_year":settings.COPYRIGHT_YEAR,
#             }
#     return render(request,"internal/index.html",context)











































