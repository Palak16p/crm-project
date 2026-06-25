from django.contrib import admin
from .models import Telecaller,LeadSourceConfig,SalesLead
from .models import Config
from django.db.models import Count
# Register your models here.

# @admin.register(Telecaller)
# class TelecallerAdmin(admin.ModelAdmin):
#     list_display = ["id","name","role","max_leads","lead_count"]
#     list_filter = ["role"]

@admin.register(SalesLead)
class SalesLeadAdmin(admin.ModelAdmin):
    # list_display=["id","telecaller","user_id"]
    list_display =["id","telecaller","user"]
    list_filter=["telecaller__role"]

    def telecaller(self,obj):
        SalesLead.objects.all().values("telecaller").annotate(total=Count("telecaller"))["total"]

@admin.register(LeadSourceConfig)
class LeadSourceConfigAdmin(admin.ModelAdmin):
    list_display=["name","get_telecallers"]

    def get_telecallers(self,obj):
        return ",".join(
                        telecaller.name for telecaller in obj.telecallers.all()
                       )
    get_telecallers.short_description="Telecallers"

admin.site.register(Telecaller)
# admin.site.register(LeadSourceConfig)
# admin.site.register(SalesLead)
admin.site.register(Config)

# In your admin.py (usually in the app that customizes the admin site), add:
admin.site.site_header = "Sales Administration"
admin.site.site_title = "Sales Admin"
admin.site.index_title = "Welcome to Sales-App Administration"











































