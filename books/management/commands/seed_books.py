from io import BytesIO
import textwrap
from PIL import Image, ImageDraw
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from books.models import Author, Book, Category, Review


def gerar_capa(titulo, autor, cor_fundo):
    img = Image.new('RGB', (300, 450), color=cor_fundo)
    draw = ImageDraw.Draw(img)
    draw.rectangle([15, 15, 285, 435], outline=(255, 255, 255), width=2)

    y = 70
    for linha in textwrap.wrap(titulo.upper(), width=22):
        draw.text((35, y), linha, fill=(255, 255, 255))
        y += 22

    draw.line([(35, y + 15), (140, y + 15)], fill=(255, 255, 255), width=2)

    y_autor = 360
    for linha in textwrap.wrap(autor, width=26):
        draw.text((35, y_autor), linha, fill=(230, 230, 230))
        y_autor += 18

    buffer = BytesIO()
    img.save(buffer, format='PNG')
    slug = ''.join(c.lower() if c.isalnum() else '_' for c in titulo)[:25]
    return ContentFile(buffer.getvalue(), name=f'{slug}.png')


class Command(BaseCommand):
    help = 'Povoa a base de dados com categorias, autores, livros e avaliações'

    def handle(self, *args, **options):
        User = get_user_model()
        special_perm = Permission.objects.get(codename='special_status')

        utilizadores = {}
        for uname, email in [
            ('leitor1', 'leitor1@bookstore.pt'),
            ('leitor2', 'leitor2@bookstore.pt'),
        ]:
            user, created = User.objects.get_or_create(
                username=uname,
                defaults={'email': email},
            )
            if created:
                user.set_password('Teste1234!')
                user.save()
            user.user_permissions.add(special_perm)
            utilizadores[uname] = user

        categorias_nomes = [
            'Clássicos',
            'Ficção Científica',
            'Fantasia',
            'Programação',
            'Romance',
            'Poesia',
        ]
        categorias = {
            nome: Category.objects.get_or_create(name=nome)[0]
            for nome in categorias_nomes
        }

        autores_dados = {
            'Eça de Queiroz': 'Escritor português do século XIX, autor de Os Maias.',
            'José Saramago': 'Prémio Nobel da Literatura em 1998.',
            'Fernando Pessoa': 'Poeta e escritor modernista português.',
            'Frank Herbert': 'Autor norte-americano criador do universo Duna.',
            'George Orwell': 'Escritor e ensaísta britânico.',
            'J.R.R. Tolkien': 'Filólogo e autor de O Senhor dos Anéis.',
            'Robert C. Martin': 'Engenheiro de software e autor de Clean Code.',
            'Eric Matthes': 'Professor e autor de livros técnicos de Python.',
            'Machado de Assis': 'Um dos maiores nomes da literatura em língua portuguesa.',
        }
        autores = {
            nome: Author.objects.get_or_create(
                name=nome, defaults={'bio': bio}
            )[0]
            for nome, bio in autores_dados.items()
        }

        livros_dados = [
            {
                'title': 'Os Maias',
                'authors': ['Eça de Queiroz'],
                'category': 'Clássicos',
                'price': '14.90',
                'cor': '#2c3e50',
                'desc': 'Crónica da vida social e política de Lisboa no final do século XIX.',
                'reviews': [('leitor1', 5, 'Obra-prima obrigatória da literatura portuguesa.')],
            },
            {
                'title': 'Memorial do Convento',
                'authors': ['José Saramago'],
                'category': 'Romance',
                'price': '17.50',
                'cor': '#6d214f',
                'desc': 'A construção do Convento de Mafra vista pelos olhos de Baltasar e Blimunda.',
                'reviews': [('leitor2', 5, 'Escrita única e envolvente.')],
            },
            {
                'title': 'Mensagem',
                'authors': ['Fernando Pessoa'],
                'category': 'Poesia',
                'price': '11.00',
                'cor': '#1e3799',
                'desc': 'Poema épico simbólico sobre a história e o destino de Portugal.',
                'reviews': [('leitor1', 4, 'Curto, intenso e cheio de simbolismo.')],
            },
            {
                'title': 'Duna',
                'authors': ['Frank Herbert'],
                'category': 'Ficção Científica',
                'price': '21.90',
                'cor': '#b33939',
                'desc': 'Intriga política, ecologia e poder no planeta desértico Arrakis.',
                'reviews': [
                    ('leitor1', 5, 'Construção de mundo incrível.'),
                    ('leitor2', 5, 'Um clássico absoluto da ficção científica.'),
                ],
            },
            {
                'title': '1984',
                'authors': ['George Orwell'],
                'category': 'Ficção Científica',
                'price': '13.50',
                'cor': '#2f3542',
                'desc': 'Distopia sobre vigilância total, controlo da linguagem e liberdade.',
                'reviews': [('leitor2', 4, 'Mais atual do que nunca.')],
            },
            {
                'title': 'O Hobbit',
                'authors': ['J.R.R. Tolkien'],
                'category': 'Fantasia',
                'price': '16.80',
                'cor': '#218c74',
                'desc': 'A viagem inesperada de Bilbo Baggins até à Montanha Solitária.',
                'reviews': [('leitor1', 5, 'Aventura leve e viciante.')],
            },
            {
                'title': 'Clean Code',
                'authors': ['Robert C. Martin'],
                'category': 'Programação',
                'price': '34.90',
                'cor': '#0a3d62',
                'desc': 'Boas práticas para escrever código legível, testável e fácil de manter.',
                'reviews': [('leitor1', 5, 'Essencial para qualquer programador.')],
            },
            {
                'title': 'Python Crash Course',
                'authors': ['Eric Matthes', 'Robert C. Martin'],
                'category': 'Programação',
                'price': '29.95',
                'cor': '#3c6382',
                'desc': 'Introdução prática e baseada em projetos à programação em Python.',
                'reviews': [('leitor2', 4, 'Ótimo para consolidar bases e projetos.')],
            },
            {
                'title': 'Dom Casmurro',
                'authors': ['Machado de Assis'],
                'category': 'Clássicos',
                'price': '12.40',
                'cor': '#4a235a',
                'desc': 'A memória e a dúvida de Bentinho sobre Capitu.',
                'reviews': [('leitor1', 5, 'Narrador brilhante que deixa o leitor a pensar.')],
            },
        ]

        for item in livros_dados:
            book, _ = Book.objects.get_or_create(
                title=item['title'],
                defaults={
                    'category': categorias[item['category']],
                    'price': item['price'],
                    'description': item['desc'],
                },
            )
            book.category = categorias[item['category']]
            book.description = item['desc']
            book.authors.set([autores[a] for a in item['authors']])

            if not book.cover:
                capa = gerar_capa(
                    item['title'], ', '.join(item['authors']), item['cor']
                )
                book.cover.save(capa.name, capa, save=False)

            book.save()

            for uname, rating, texto in item['reviews']:
                Review.objects.get_or_create(
                    book=book,
                    author=utilizadores[uname],
                    defaults={'rating': rating, 'review': texto},
                )

        self.stdout.write(
            self.style.SUCCESS('Base de dados povoada com sucesso (9 livros criados)!')
        )
