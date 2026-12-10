from django.db.models import Q
from django_filters import rest_framework as filters

from articles.models import Article


class ArticleFilter(filters.FilterSet):
    tag = filters.CharFilter(field_name="tag_list__name")
    author = filters.CharFilter(field_name="author__username")
    favorited = filters.CharFilter(field_name="favored_by__username")
    q = filters.CharFilter(method="filter_q")

    def filter_q(self, queryset, name, value):
        text = value.strip()
        if not text:
            return queryset
        return queryset.filter(
            Q(title__icontains=text) | Q(description__icontains=text)
        )

    class Meta:
        model = Article
        fields = ["author", "tag", "favorited", "q"]
