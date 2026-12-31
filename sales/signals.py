from django.db.models.signals import post_save
from django.db.models.signals import pre_save
from django.dispatch import receiver
from .models import SalesLead, Telecaller
from django.db.models import F

@receiver(post_save,sender=SalesLead)
def increment_leads(sender,instance,created,**kwargs):
    if created:
        # print("🚀 signals.py loaded")
        instance.telecaller.max_leads+=1
        instance.telecaller.save()

### Using Update method...
# @receiver(post_save,sender=Telecaller)
# def increment_telecallers(sender,instance,created,**kwargs):
#
#     if instance.role=="sales":
#         Telecaller.objects.filter(pk=instance.pk).update(max_leads=F("max_leads")+1)

###Using disconnect-connect...
#Disconnect / connect signals carefully (less recommended)
# @receiver(post_save,sender=Telecaller)
# def increment_telecallers(sender,instance,created,**kwargs):
#
#     if instance.role=="sales":
#         instance.max_leads+=1
#         post_save.disconnect(receiver=increment_telecallers,sender=Telecaller)
#         instance.save()
#         post_save.connect(receiver=increment_telecallers,sender=Telecaller)

###Using attribute...
@receiver(post_save,sender=Telecaller)
def increment_telecallers(sender,instance,created,**kwargs):

    #The hasattr() function returns true if the specified object has the specified attribute, otherwise False.
    #The getattr() function returns the value of the specified attribute (property or method).
    #The setattr() function returns sets an attribute (property/method) of an object
    if hasattr(instance,"_dirty"): # (object,attribute)
       print("before")
       return

    if created and instance.role=="sales":
        instance._dirty=True
        print("after")
        instance.max_leads+=1
        instance.save()






































# @receiver(post_save,sender=Telecaller)
# def increment_telecallers(sender,instance,created,**kwargs):
#
#     ## if getattr(instance,"signal_running",False):
#     ##     return
#     if instance.role=="sales":
#         ## instance.signal_running=True
#         ## Telecaller.objects.filter(pk=instance.pk).update(max_leads=F("max_leads")+1)
#         instance.max_leads+=1
#         instance.save()





























