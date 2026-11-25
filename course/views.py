from django.shortcuts import render
from django.shortcuts import get_object_or_404

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from course.models import Course

from course.serialiers import CourseSerializer

from accounts.permissions import IsTrainerUser


class CourseListView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    def get(self,request):

        instance=Course.objects.filter(trainer=request.user)

        serializer_inst=CourseSerializer(instance,many=True)

        return Response(data=serializer_inst.data)

class CourseCreateView(APIView):

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsTrainerUser]

    def post(self,request):

        form_data=request.data

        serializer_inst=CourseSerializer(data=form_data)

        if serializer_inst.is_valid():

            serializer_inst.save(trainer=request.user)

            return Response(data=serializer_inst.data)

        else:

            return Response(data=serializer_inst.errors)

class CourseRetriveView(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsTrainerUser]

    def get(self,request,pk=None):

        instance = get_object_or_404(Course,id=pk)
        serializer_instance = CourseSerializer(instance)

        return Response(data=serializer_instance.data)


from course.permissions import IsOwner

class CourseUpdateDeleteView(APIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [IsOwner]

    def put(self,request,pk=None):

        form_data = request.data

        instance = get_object_or_404(Course,id=pk)

        self.check_object_permissions(request,instance)

        serializer_instance = CourseSerializer(data=form_data,instance=instance)

        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(data=serializer_instance.data)
        else:
            return Response(data=serializer_instance.errors)

    def delete(self,request,pk=None):

        instance = get_object_or_404(Course,id=pk)
        self.check_object_permissions(request,instance)
        instance.delete()

        return Response(data={"Message":"Entry Deleted"})