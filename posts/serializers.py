from rest_framework import serializers

from posts.models import Post, Like, Comment


class PostSerializer(serializers.ModelSerializer):

    class Meta:
        model = Post
        fields = ("id", "content", "author", "date_created")
        read_only_fields = ("author", "date_created")


class LikeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Like
        fields = ("id", "user", "post")
        read_only_fields = ("user", "post")


class CommentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Comment
        fields = ("id", "author", "content", "post", "date_created")
        read_only_fields = ("author", "post", "date_created")
