from rest_framework import serializers
from .models import Telecaller,SalesLead

class TelecallerSerializer(serializers.ModelSerializer):
    class Meta:
        model=Telecaller
        fields='__all__' # OR ['name','role','max_leads']
        # read_only_fields = ('id',)


class SalesLeadSerializer(serializers.ModelSerializer):
    user_name=serializers.CharField(source='user.username',read_only=True)
    telecaller=TelecallerSerializer(read_only=True)

    class Meta:
        model=SalesLead
        fields=[
                "id",
                "user_name",
                "telecaller"
               ] # OR '__all__'



































































