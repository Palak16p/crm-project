from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Telecaller(models.Model):

    ROLE_CHOICES=[
                 ('sales','Sales'),
                 ('manager','Manager'),
                 ]

    name=models.CharField(max_length=100)
    role=models.CharField(max_length=100,choices=ROLE_CHOICES)
    max_leads=models.IntegerField(default=0)

    def __str__(self):
        return self.name

    # def save(self,*args,**kwargs):
    #     if self.pk:
    #         old=Telecaller.objects.get(pk=self.pk)
    #         if old.role!="sales" and self.role=="sales":
    #             self.max_leads+=1
    #
    #     else :
    #         if self.role=="sales":
    #             self.max_leads+=1
    #
    #     super().save(*args,**kwargs)

class LeadSourceConfig(models.Model):

    name=models.CharField(max_length=100)
    telecallers=models.ManyToManyField(Telecaller)

    def __str__(self):
        return self.name

class SalesLead(models.Model):
    telecaller=models.ForeignKey(Telecaller, on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        # return self.user.username
        return str(self.user_id)

##Overriding the save() Method...
    # def save(self,*args,**kwargs):
    #     is_new = self.pk is None
    #     # self.telecaller.save()
    #     super().save(*args,**kwargs)
    #
    #     if is_new:
    #         self.telecaller.max_leads +=1
    #         self.telecaller.save()

#Using Django Signals (Recommended)...
    # @receiver(post_save, sender=Lead)
    # def increment_telecaller_leads(sender, instance, created, **kwargs):
    #     # Only run when a new lead is created and a telecaller is assigned
    #     if created and instance.telecaller:
    #         # Use select_for_update to prevent race conditions in high-traffic apps
    #         with transaction.atomic():
    #             telecaller = instance.telecaller
    #             telecaller.max_leads += 1
    #             telecaller.save(update_fields=['max_leads'])

class Config(models.Model):
    CONFIG_TYPE=[
                 (1,"String"),
                 (2,"Int"),
                 (3,"Boolean"),
                 (4,"Array"),
                 (5,"Array Of Ids"),
                 (10,"JSON")
                ]
    key=models.CharField(max_length=100)
    value=models.TextField()
    config_type=models.IntegerField(choices=CONFIG_TYPE)

    def __str__(self):
        return self.key





















