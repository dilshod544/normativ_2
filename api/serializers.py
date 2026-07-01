from importlib.resources import contents

from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model=Post
        fields='__all__'

    def validate_title(self, value):
        if not value or value.strip()=='':
            raise serializers.ValidationError('Title bosh bolishi mumkin emas!!')
        return value

    def validate(self,attrs):
        content=attrs.get('content','')
        if len(content)<10:
            raise serializers.ValidationError({
                'content':'Kamida 10 ta belgi bolsin!'
            })
        return attrs


