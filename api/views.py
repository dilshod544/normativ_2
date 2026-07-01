from django.db.models.signals import post_save
from django.shortcuts import render , get_object_or_404
from rest_framework.response import Response
from rest_framework.utils.representation import serializer_repr
from rest_framework.views import APIView
from .models import Post
from .serializers import PostSerializer
from rest_framework import status

class PostCreateAPIView(APIView):

    def get(self,request):
        post=Post.objects.all()
        serilaizer=PostSerializer(post , many=True)
        return Response(serilaizer.data , status=status.HTTP_200_OK)

    def post(self, request):
        serializer=PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data , status=status.HTTP_201_CREATED)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

class PostDetailAPIView(APIView):

    def get(self, request, pk):
        post=get_object_or_404(Post, pk=pk)
        serializer=PostSerializer(post)
        return Response(serializer.data , status=status.HTTP_200_OK)

    def put(self,request, pk):
        post=get_object_or_404(Post,pk=pk)
        serializer=PostSerializer(post ,  data= request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data ,  status=status.HTTP_200_OK)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    def delete(self,request,pk):
        post=get_object_or_404(Post,pk=pk)
        post.delete()
        return Response({
            'message':'Ochirildi!'
        }, status=status.HTTP_204_NO_CONTENT )


