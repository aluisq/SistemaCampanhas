from django.urls import path
from . import views

urlpatterns = [
    # Campanhas
    path('', views.CampanhaListView.as_view(), name='campanha_list'), # Root of core app
    path('campanhas/', views.CampanhaListView.as_view(), name='campanha_list_explicit'),
    path('campanhas/nova/', views.CampanhaCreateView.as_view(), name='campanha_create'),
    path('campanhas/<int:pk>/', views.CampanhaDetailView.as_view(), name='campanha_detail'),
    path('campanhas/<int:pk>/editar/', views.CampanhaUpdateView.as_view(), name='campanha_update'),
    path('campanhas/<int:pk>/excluir/', views.CampanhaDeleteView.as_view(), name='campanha_delete'),
    path('campanhas/<int:pk>/ativar/', views.activate_campanha, name='campanha_activate'),
    path('campanhas/<int:pk>/desativar/', views.deactivate_campanha, name='campanha_deactivate'),

    # Publicações (Nested)
    path('campanhas/<int:campanha_id>/publicacoes/nova/', views.PublicacaoCreateView.as_view(), name='publicacao_create'),
    path('campanhas/<int:campanha_id>/publicacoes/<int:pk>/editar/', views.PublicacaoUpdateView.as_view(), name='publicacao_update'),
    path('campanhas/<int:campanha_id>/publicacoes/<int:pk>/excluir/', views.PublicacaoDeleteView.as_view(), name='publicacao_delete'),
    path('publicacoes/<int:pk>/toggle/', views.toggle_publicacao_status, name='publicacao_toggle'),

    # Filtros
    path('filtros/', views.FiltroFonteListView.as_view(), name='filtro_list'),
    path('filtros/novo/', views.FiltroFonteCreateView.as_view(), name='filtro_create'),
    path('filtros/<int:pk>/editar/', views.FiltroFonteUpdateView.as_view(), name='filtro_update'),
    path('filtros/<int:pk>/excluir/', views.FiltroFonteDeleteView.as_view(), name='filtro_delete'),
    
    # Histórico
    path('historico/', views.HistoricoListView.as_view(), name='historico_list'),
]
