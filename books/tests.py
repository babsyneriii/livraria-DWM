from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.db import IntegrityError
from django.test import TestCase
from django.urls import reverse
from .models import Author, Book, Category, Review


class BookstoreTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            username='reviewuser',
            email='reviewuser@email.com',
            password='testpass123',
        )
        cls.special_permission = Permission.objects.get(
            codename='special_status'
        )

        cls.category = Category.objects.create(name='Programação')
        cls.author = Author.objects.create(
            name='Robert C. Martin',
            bio='Autor de Clean Code.',
        )

        cls.book = Book.objects.create(
            title='Clean Code',
            category=cls.category,
            description='Boas práticas de desenvolvimento de software.',
            price='34.90',
        )
        cls.book.authors.add(cls.author)

        cls.review = Review.objects.create(
            book=cls.book,
            author=cls.user,
            rating=5,
            review='Livro excelente!',
        )

    def test_book_listing_and_relationships(self):
        self.assertEqual(f'{self.book.title}', 'Clean Code')
        self.assertEqual(self.book.category.name, 'Programação')
        self.assertEqual(self.book.authors.count(), 1)
        self.assertEqual(self.book.authors.first().name, 'Robert C. Martin')
        self.assertEqual(f'{self.book.price}', '34.90')
        self.assertEqual(self.book.average_rating(), 5.0)

    def test_unique_review_constraint(self):
        with self.assertRaises(IntegrityError):
            Review.objects.create(
                book=self.book,
                author=self.user,
                rating=4,
                review='Segunda avaliação duplicada.',
            )

    def test_book_list_view_for_logged_in_user(self):
        self.client.login(email='reviewuser@email.com', password='testpass123')
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Clean Code')
        self.assertContains(response, 'Robert C. Martin')
        self.assertTemplateUsed(response, 'books/book_list.html')

    def test_book_list_view_for_logged_out_user(self):
        self.client.logout()
        response = self.client.get(reverse('book_list'))
        self.assertEqual(response.status_code, 302)
        self.assertRedirects(
            response, f"{reverse('account_login')}?next=/books/"
        )

    def test_book_detail_view_with_permissions(self):
        self.client.login(email='reviewuser@email.com', password='testpass123')
        self.user.user_permissions.add(self.special_permission)
        response = self.client.get(self.book.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Clean Code')
        self.assertContains(response, 'Livro excelente!')
        self.assertTemplateUsed(response, 'books/book_detail.html')

    def test_search_results_view(self):
        response = self.client.get(
            reverse('search_results'), {'q': 'Robert'}
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Clean Code')

        no_response = self.client.get(
            reverse('search_results'), {'q': 'Inexistente'}
        )
        self.assertEqual(no_response.status_code, 200)
        self.assertNotContains(no_response, 'Clean Code')
