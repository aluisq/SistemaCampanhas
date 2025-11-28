from django.contrib import admin
from .models import FiltroFonte, Campanha, Publicacao, HistoricoExecucao

@admin.register(FiltroFonte)
class FiltroFonteAdmin(admin.ModelAdmin):
    list_display = ('nome', 'tipo_filtro', 'created_at', 'updated_at')
    search_fields = ('nome', 'descricao')
    list_filter = ('tipo_filtro',)

class PublicacaoInline(admin.TabularInline):
    model = Publicacao
    extra = 0

class HistoricoExecucaoInline(admin.TabularInline):
    model = HistoricoExecucao
    extra = 0
    readonly_fields = ('data_execucao', 'status', 'frequencia_snapshot', 'detalhes')
    can_delete = False

@admin.register(Campanha)
class CampanhaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'status', 'frequencia', 'data_inicio', 'data_fim')
    list_filter = ('status', 'frequencia')
    search_fields = ('nome', 'assunto')
    inlines = [PublicacaoInline, HistoricoExecucaoInline]

@admin.register(Publicacao)
class PublicacaoAdmin(admin.ModelAdmin):
    list_display = ('campanha', 'tipo_publicacao', 'filtro', 'status')
    list_filter = ('tipo_publicacao', 'status')
    search_fields = ('campanha__nome', 'conteudo')

@admin.register(HistoricoExecucao)
class HistoricoExecucaoAdmin(admin.ModelAdmin):
    list_display = ('campanha', 'data_execucao', 'status')
    list_filter = ('status', 'data_execucao')
    search_fields = ('campanha__nome',)
    readonly_fields = ('data_execucao', 'status', 'frequencia_snapshot', 'detalhes')
