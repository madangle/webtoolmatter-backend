from rest_framework import serializers
from .models import Blog

class BlogListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = (
            'id',
            'title',
            'slug',
            'short_description',
            'created_at',
        )


class BlogDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Blog
        fields = (
            'id',
            'title',
            'slug',
            'content',
            'seo_title',
            'seo_description',
            'created_at',
        )
