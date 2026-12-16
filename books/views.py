from django.contrib.auth.mixins import (
    LoginRequiredMixin,
    PermissionRequiredMixin,
)
from django.db.models import Q
from django.shortcuts import redirect
from django.views.generic import ListView, DetailView
from .forms import ReviewForm
from .models import Book, Category, Review


class BookListView(LoginRequiredMixin, ListView):
    model = Book
    context_object_name = 'book_list'
    template_name = 'books/book_list.html'
    login_url = 'account_login'

    def get_queryset(self):
        queryset = (
            Book.objects.select_related('category')
            .prefetch_related('authors', 'reviews')
            .order_by('title')
        )
        category_id = self.request.GET.get('category')
        if category_id:
            queryset = queryset.filter(category_id=category_id)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = Category.objects.order_by('name')
        context['selected_category'] = self.request.GET.get('category', '')
        return context


class BookDetailView(
    LoginRequiredMixin,
    PermissionRequiredMixin,
    DetailView,
):
    model = Book
    context_object_name = 'book'
    template_name = 'books/book_detail.html'
    login_url = 'account_login'
    permission_required = 'books.special_status'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        existing_review = Review.objects.filter(
            book=self.object, author=self.request.user
        ).first()
        context['form'] = kwargs.get('form') or ReviewForm(instance=existing_review)
        context['user_review'] = existing_review
        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = ReviewForm(request.POST)
        if form.is_valid():
            Review.objects.update_or_create(
                book=self.object,
                author=request.user,
                defaults={
                    'rating': form.cleaned_data['rating'],
                    'review': form.cleaned_data['review'],
                },
            )
            return redirect(self.object.get_absolute_url())
        return self.render_to_response(self.get_context_data(form=form))


class SearchResultsListView(ListView):
    model = Book
    context_object_name = 'book_list'
    template_name = 'books/search_results.html'

    def get_queryset(self):
        query = self.request.GET.get('q', '').strip()
        if not query:
            return Book.objects.none()
        return (
            Book.objects.filter(
                Q(title__icontains=query)
                | Q(authors__name__icontains=query)
                | Q(category__name__icontains=query)
            )
            .select_related('category')
            .prefetch_related('authors', 'reviews')
            .distinct()
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context
