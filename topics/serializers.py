
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer

from topics.models import Module



class ModuleSerializers(serializers.ModelSerializer):

    class Meta:
        model = Module
        fields = "__all__"
        read_only_fields = ["id","course_reference","created_at","updated_at"]



