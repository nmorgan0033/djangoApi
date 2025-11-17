from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    postal_image = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'title', 'summary', 'content', 'postal_image', 'image', 'created_at']

    def get_postal_image(self, obj):
        request = self.context.get('request')
        if obj.postal_image and request:
            return request.build_absolute_uri(obj.postal_image.url)
        return None