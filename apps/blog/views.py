from rest_framework.generics import ListAPIView, RetrieveAPIView
from .models import Blog
from .serializers import BlogListSerializer, BlogDetailSerializer

class BlogListAPIView(ListAPIView):
    queryset = Blog.objects.filter(status='published')
    serializer_class = BlogListSerializer


class BlogDetailAPIView(RetrieveAPIView):
    queryset = Blog.objects.filter(status='published')
    serializer_class = BlogDetailSerializer
    lookup_field = 'slug'
