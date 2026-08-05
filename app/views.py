from turtle import st

from app.models import Student 
from app.serializers import StudentSerializer
from django.http import Http404
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView


# Funtion based views
# @api_view(['GET', 'POST'])
# def student_list(req):
#     if req.method == 'POST':
#             serializer = StudentSerializer(data=req.data)
#             if serializer.is_valid():
#                 serializer.save()
#                 return Response(serializer.data, status=status.HTTP_201_CREATED)
#             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#     snippets = Student.objects.all()
#     serializer = StudentSerializer(snippets, many=True)
#     return Response(serializer.data)

# @api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
# def stu_detail(req,pk):
#         try:
#             snippet = Student.objects.get(id=pk)
#         except Student.DoesNotExist:
#             raise Http404
#         if req.method == 'PUT':
#                 serializer = StudentSerializer(snippet, data=req.data)
#                 if serializer.is_valid():
#                     serializer.save()
#                     return Response(serializer.data)
#                 return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#         if req.method == 'PATCH':
#                 serializer = StudentSerializer(snippet, data=req.data,partial=True)
#                 if serializer.is_valid():
#                     serializer.save()
#                     return Response(serializer.data)
#                 return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#         if req.method == 'DELETE':
#             snippet.delete()
#             return Response(status=status.HTTP_204_NO_CONTENT)

#         else:
#             serializer = StudentSerializer(snippet)
#         return Response(serializer.data)


# Class based views

# multiple Data Fetching and Posting

# class student_list(APIView):

#     def get(self, request, format=None):
#         snippets = Student.objects.all()
#         serializer = StudentSerializer(snippets, many=True)
#         return Response(serializer.data)

#     def post(self, request, format=None):
#         serializer = StudentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# # single Data Fetching, Updating and Deleting

# class stu_detail(APIView):
#     def get_object(self, pk):
#         try:
#             return Student.objects.get(pk=pk)
#         except Student.DoesNotExist:
#             raise Http404

#     def get(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         serializer = StudentSerializer(snippet)
#         return Response(serializer.data)

#     def put(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         serializer = StudentSerializer(snippet, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
#     def patch(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         serializer = StudentSerializer(snippet, data=request.data,partial=True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def delete(self, request, pk, format=None):
#         snippet = self.get_object(pk)
#         snippet.delete()
#         msg="Data Deleted Successfully"
#         return Response({ msg})



# Mixing Based Views 
# from .models import Student
# from .serializers import StudentSerializer
# from rest_framework import mixins
# from rest_framework import generics


# class student_list(
#     mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView
# ):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer

#     def get(self, request, *args, **kwargs):
#         return self.list(request, *args, **kwargs)

#     def post(self, request, *args, **kwargs):
#         return self.create(request, *args, **kwargs)



# class stu_detail(
#     mixins.RetrieveModelMixin,
#     mixins.UpdateModelMixin,
#     mixins.DestroyModelMixin,
#     generics.GenericAPIView,
# ):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer
#     def get(self, request, *args, **kwargs):
#         return self.retrieve(request, *args, **kwargs)

#     def put(self, request, *args, **kwargs):
#         return self.update(request, *args, **kwargs)
    
#     def patch(self, request, *args, **kwargs):
#         return self.update(request,partial=True, *args, **kwargs)

#     def delete(self, request, *args, **kwargs):
#         return self.destroy(request, *args, **kwargs)




# Generic Class Based Views

# from .models import Student
# from .serializers import StudentSerializer
# from rest_framework import generics


# class student_list(generics.ListCreateAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer


# class stu_detail(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Student.objects.all()
#     serializer_class = StudentSerializer





"""ViewSet class based views"""


# from django.shortcuts import render
# from app.models import Student
# from django.shortcuts import get_object_or_404
# from app.serializers import StudentSerializer
# from rest_framework import viewsets
# from rest_framework.response import Response
# from rest_framework import status
# from django.http import Http404

# class studentViewSet(viewsets.ViewSet):
#     def list(self, request):
#         snippets = Student.objects.all()
#         serializer = StudentSerializer(snippets, many=True)
#         return Response(serializer.data)

#     def create(self, request):
#         serializer = StudentSerializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_201_CREATED)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        

#     def retrieve(self, request, pk=None):
#         # snippet = self.get_object(pk)
#         snippet = Student.objects.filter(id=pk)
#         serializer = StudentSerializer(snippet)
#         return Response(serializer.data)

#     def update(self, request, pk=None):
#         snippet = self.get_object(pk)
#         serializer = StudentSerializer(snippet, data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

#     def partial_update(self, request, pk=None):
#         snippet = self.get_object(pk)
#         serializer = StudentSerializer(snippet, data=request.data , partial = True)
#         if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data)
#         return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


#     def destroy(self, request, pk=None):
#         snippet = self.get_object(pk)
#         snippet.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)


"""modelViewSet class based views"""
from rest_framework import viewsets
class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
