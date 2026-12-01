from django.db.models import Q
from rest_framework import status
from rest_framework.generics import (ListCreateAPIView,
                                     RetrieveUpdateDestroyAPIView,
                                     ListAPIView,
                                     get_object_or_404,
                                     RetrieveDestroyAPIView
                                     )
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from posts.permissions import IsPostAuthorOrReadOnly
from posts.models import (Post,
                          Like,
                          Comment
                          )
from posts.serializers import (PostSerializer,
                               LikeSerializer,
                               CommentSerializer
                               )
from users.models import Follow


class PostView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer
    queryset = Post.objects.all()

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)


class PostDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticated, IsPostAuthorOrReadOnly]
    serializer_class = PostSerializer
    queryset = Post.objects.all()


class FeedView(ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PostSerializer

    def get_queryset(self):
        following_ids = Follow.objects.filter(
            follower=self.request.user
        ).values_list("following_id", flat=True)

        return Post.objects.filter(
            Q(author=self.request.user) | Q(author_id__in=following_ids)
        ).distinct().order_by("-date_created")


class PostSearchView(ListAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        hashtag = self.request.query_params.get("hashtag", "").strip()
        return Post.objects.filter(content__icontains=hashtag)


class LikeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        post = get_object_or_404(Post, pk=kwargs["post_id"])
        like, created = Like.objects.get_or_create(
            user=request.user,
            post=post,
        )
        response_status = (
            status.HTTP_201_CREATED if created else status.HTTP_200_OK
        )
        return Response(LikeSerializer(like).data, status=response_status)

    def delete(self, request, *args, **kwargs):
        post = get_object_or_404(Post, pk=kwargs["post_id"])
        Like.objects.filter(user=request.user, post=post).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class CommentView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(post_id=self.kwargs["post_id"])

    def perform_create(self, serializer):
        post = get_object_or_404(Post, pk=self.kwargs["post_id"])
        serializer.save(author=self.request.user, post=post)


class CommentDetailView(RetrieveDestroyAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = CommentSerializer

    def get_queryset(self):
        return Comment.objects.filter(author=self.request.user)
