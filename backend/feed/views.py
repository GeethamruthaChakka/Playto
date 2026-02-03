from django.db import transaction
from django.db.models import Count, Q
from django.utils.timezone import now, timedelta
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Post, Like
from .serializers import PostSerializer

class FeedView(APIView):
    def get(self, request):
        posts = Post.objects.prefetch_related(
            "comments__replies__replies"
        ).select_related("author")
        return Response(PostSerializer(posts, many=True).data)

class LikeView(APIView):
    @transaction.atomic
    def post(self, request):
        Like.objects.create(
            user=request.user,
            post_id=request.data.get("post_id"),
            comment_id=request.data.get("comment_id")
        )
        return Response({"status": "liked"})

class LeaderboardView(APIView):
    def get(self, request):
        since = now() - timedelta(hours=24)

        users = User.objects.annotate(
            karma=(
                Count("like", filter=Q(like__created_at__gte=since, like__post__isnull=False)) * 5 +
                Count("like", filter=Q(like__created_at__gte=since, like__comment__isnull=False))
            )
        ).order_by("-karma")[:5]

        return Response([
            {"user": u.username, "karma": u.karma} for u in users
        ])
