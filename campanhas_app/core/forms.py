from django import forms
from .models import Campanha, Publicacao, FiltroFonte

class CampanhaForm(forms.ModelForm):
    class Meta:
        model = Campanha
        exclude = ['created_by', 'updated_by', 'created_at', 'updated_at', 'status']
        widgets = {
            'data_inicio': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'data_fim': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'assunto': forms.TextInput(attrs={'class': 'form-control'}),
            'frequencia': forms.Select(attrs={'class': 'form-select'}),
        }

class PublicacaoForm(forms.ModelForm):
    class Meta:
        model = Publicacao
        exclude = ['created_by', 'updated_by', 'created_at', 'updated_at', 'campanha', 'status']
        widgets = {
            'filtro': forms.Select(attrs={'class': 'form-select'}),
            'tipo_publicacao': forms.Select(attrs={'class': 'form-select', 'id': 'id_tipo_publicacao'}),
            'conteudo': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'imagem': forms.FileInput(attrs={'class': 'form-control'}),
            'link': forms.URLInput(attrs={'class': 'form-control'}),
        }

class FiltroFonteForm(forms.ModelForm):
    class Meta:
        model = FiltroFonte
        exclude = ['created_by', 'updated_by', 'created_at', 'updated_at']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'tipo_filtro': forms.Select(attrs={'class': 'form-select'}),
            'arquivo': forms.FileInput(attrs={'class': 'form-control'}),
            'db_host': forms.TextInput(attrs={'class': 'form-control'}),
            'db_port': forms.TextInput(attrs={'class': 'form-control'}),
            'db_name': forms.TextInput(attrs={'class': 'form-control'}),
            'db_user': forms.TextInput(attrs={'class': 'form-control'}),
            'db_password': forms.PasswordInput(attrs={'class': 'form-control'}),
            'sql_query': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
