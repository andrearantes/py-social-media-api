from django.urls import path
from posts.views import (PostView,
                         PostDetailView,
                         FeedView,
                         PostSearchView,
                         LikeView,
                         CommentView,
                         CommentDetailView
                         )


urlpatterns = [
    path("posts/", PostView.as_view(),
         name="post-list-create"),
    path("posts/<int:pk>/", PostDetailView.as_view(),
         name="post-detail"),
    path("feed/", FeedView.as_view(),
         name="feed"),
    path("posts/search/", PostSearchView.as_view(),
         name="search"),
    path("posts/<int:post_id>/like/", LikeView.as_view(),
         name="like"),
    path("posts/<int:post_id>/comments/", CommentView.as_view(),
         name="comment-list-create"),
    path("comments/<int:pk>/", CommentDetailView.as_view(),
         name="comment-detail"),

]
