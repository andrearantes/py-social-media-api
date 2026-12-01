from rest_framework import serializers
from django.contrib.auth import get_user_model

from posts.models import Post
from users.models import Profile, Follow


User = get_user_model()


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ("username", "email", "password")
        extra_kwargs = {
            "password": {"write_only": True},
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user)
        return user


class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile
        fields = ("user", "bio", "image")
        read_only_fields = ("user",)


class PublicProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Profile
        fields = ("username", "bio", "image")


class PublicUserSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ("username",)


class FollowSerializer(serializers.ModelSerializer):
    follower = serializers.CharField(source="follower.username",
                                     read_only=True
                                     )
    following = serializers.CharField(source="following.username",
                                      read_only=True
                                      )

    class Meta:
        model = Follow
        fields = ("follower", "following")


class PostSerializer(serializers.ModelSerializer):

    class Meta:
        model = Post
        fields = ("title", "content", "image")
