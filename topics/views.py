from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404

from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework import serializers
from rest_framework.response import Response

from course.permissions import IsOwner
from course.models import Course

from topics.serializers import ModuleSerializers
from topics.models import Module



class ModuleCreateView(APIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsOwner]

    def post(self,request,pk=None):

        course_reference_id = pk
        # course_object = Course.objects.get(id = course_reference_id)
        course_object = get_object_or_404(Course,id=course_reference_id)

        # validation part start
        # if course_object is None:
        #     raise serializers.ValidationError("Invalied Course || course doesnot exist")

        form_data = request.data
        serializer_instacne = ModuleSerializers(data = form_data)

        if serializer_instacne.is_valid():
            serializer_instacne.save(course_reference=course_object)
            return Response(data=serializer_instacne.data)

        else:
            return Response(data=serializer_instacne.errors)


from rest_framework.generics import RetrieveAPIView,UpdateAPIView,DestroyAPIView

class ModuleRetriveUpdateDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsOwner]

    serializer_class = ModuleSerializers
    queryset = Module.objects.all()