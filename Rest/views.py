#from django.http import JsonResponse
from django.shortcuts import render
from .models import Post
from .serializers import PostSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response


# Create your views here.
def index(request):
    return render(request, 'index.html')

@api_view(['GET'])
def post(request):
    if request.method == 'GET':
        posts = Post.objects.all()
        serializer = PostSerializer(posts, many=True, context={'request': request})
        #return JsonResponse({"posts": serializer.data}, safe=False)
        return Response({"posts": serializer.data})

    
