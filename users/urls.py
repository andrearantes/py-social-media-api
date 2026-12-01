from django.urls import path
from users.views import (UserRegistrationView,
                         UserLogoutView,
                         ProfileView,
                         PublicProfileDetailView,
                         PublicProfileView,
                         FollowView,
                         FollowingListView,
                         FollowersListView,
                         )

urlpatterns = [
    path("users/", UserRegistrationView.as_view(),
         name="user-create"),
    path("logout/", UserLogoutView.as_view(),
         name="logout"),
    path("profile/", ProfileView.as_view(),
         name="profile"),
    path("users/search/", PublicProfileView.as_view(),
         name="user-search"),
    path("profiles/<str:username>/", PublicProfileDetailView.as_view(),
         name="public-profile"),
    path("follow/<str:username>/", FollowView.as_view(),
         name="follow"),
    path("following/", FollowingListView.as_view(),
         name="following"),
    path("followers/", FollowersListView.as_view(),
         name="followers"),

]
