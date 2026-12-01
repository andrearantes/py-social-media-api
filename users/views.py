from django.contrib.auth import get_user_model
from rest_framework.generics import (CreateAPIView,
                                     RetrieveUpdateAPIView,
                                     ListAPIView,
                                     RetrieveAPIView,
                                     get_object_or_404
                                     )
from rest_framework.permissions import (AllowAny,
                                        IsAuthenticated
                                        )
from rest_framework.views import APIView
from rest_framework.response import Response
from users.models import (Profile,
                          Follow
                          )
from users.serializers import (UserSerializer,
                               ProfileSerializer,
                               PublicProfileSerializer,
                               FollowSerializer,
                               )
from rest_framework import status


User = get_user_model()


class UserRegistrationView(CreateAPIView):
    permission_classes = [AllowAny]
    serializer_class = UserSerializer


class UserLogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        request.user.auth_token.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class ProfileView(RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer

    def get_object(self):
        return self.request.user.profile


class PublicProfileView(ListAPIView):
    permission_classes = [AllowAny]
    serializer_class = PublicProfileSerializer

    def get_queryset(self):
        search = self.request.query_params.get("search", "")
        return Profile.objects.filter(user__username__icontains=search)


class MyProfileView(RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = ProfileSerializer

    def get_object(self):
        return self.request.user.profile


class PublicProfileDetailView(RetrieveAPIView):
    permission_classes = [AllowAny]
    serializer_class = PublicProfileSerializer
    queryset = Profile.objects.select_related("user").all()
    lookup_field = "user__username"
    lookup_url_kwarg = "username"


class FollowView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        target = get_object_or_404(
            get_user_model(),
            username=kwargs["username"],
        )
        if target == request.user:
            return Response(
                {"detail": "You can't follow yourself!."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        _, created = Follow.objects.get_or_create(
            follower=request.user,
            following=target,
        )
        response_status = (
            status.HTTP_201_CREATED if created else status.HTTP_200_OK
        )
        return Response({"detail": "Follow registered."},
                        status=response_status
                        )

    def delete(self, request, *args, **kwargs):
        target = get_object_or_404(
            get_user_model(),
            username=kwargs["username"],
        )
        Follow.objects.filter(
            follower=request.user,
            following=target,
        ).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class FollowingListView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = FollowSerializer

    def get_queryset(self):
        return Follow.objects.filter(follower=self.request.user)


class FollowersListView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = FollowSerializer

    def get_queryset(self):
        return Follow.objects.filter(following=self.request.user)
