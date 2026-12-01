from django.db import models
from django.conf import settings


class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(
        upload_to="posts/",
        blank=True,
        null=True,
    )
    author = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.CASCADE
                               )
    date_created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date_created"]


class Like(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE
                             )
    post = models.ForeignKey(Post,
                             on_delete=models.CASCADE,
                             related_name="likes"
                             )

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=("user", "post"),
                                    name="unique_post_like"
                                    )
        ]


class Comment(models.Model):
    post = models.ForeignKey(Post,
                             on_delete=models.CASCADE,
                             related_name="comments"
                             )
    author = models.ForeignKey(settings.AUTH_USER_MODEL,
                               on_delete=models.CASCADE
                               )
    content = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
