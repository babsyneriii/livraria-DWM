from django import forms
from .models import Review


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'review']
        widgets = {
            'rating': forms.Select(attrs={'class': 'form-select form-control'}),
            'review': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 3,
                    'placeholder': 'Escreve a tua opinião sobre este livro...',
                }
            ),
        }
        labels = {
            'rating': 'Classificação',
            'review': 'Comentário',
        }
