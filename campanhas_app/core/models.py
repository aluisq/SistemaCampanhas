from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from datetime import date
import math

# ==============================================================================
# 1. MIXIN DE AUDITORIA (Base para todas as tabelas)
# ==============================================================================
class AuditoriaModel(models.Model):
    """
    Adiciona automaticamente campos de rastreamento:
    - Quem criou e quando.
    - Quem atualizou e quando.
    """
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Criado em")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Atualizado em")

    created_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="%(class)s_created",
        verbose_name="Criado por"
    )
    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="%(class)s_updated",
        verbose_name="Atualizado por"
    )

    class Meta:
        abstract = True


# ==============================================================================
# 2. BIBLIOTECA DE FILTROS (Origem dos Dados)
# ==============================================================================
class FiltroFonte(AuditoriaModel):
    """
    Cadastro reutilizável de fontes de dados (SQL ou Planilhas).
    O usuário cria aqui e seleciona na Publicação.
    """
    TIPO_FILTRO_CHOICES = [
        ('sql', 'Banco de Dados (SQL)'),
        ('planilha', 'Planilha (Excel/CSV)'),
    ]

    # Nome amigável para aparecer no Dropdown (ex: "Clientes Inadimplentes 2024")
    nome = models.CharField(max_length=100, verbose_name="Nome do Filtro")
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")

    tipo_filtro = models.CharField(max_length=20, choices=TIPO_FILTRO_CHOICES, default='sql')

    # --- Configuração para Planilha ---
    arquivo = models.FileField(upload_to='filtros/', null=True, blank=True)

    # --- Configuração para SQL ---
    db_host = models.CharField(max_length=200, blank=True, verbose_name="Host")
    db_port = models.CharField(max_length=10, blank=True, verbose_name="Porta")
    db_name = models.CharField(max_length=200, blank=True, verbose_name="Database")
    db_user = models.CharField(max_length=200, blank=True, verbose_name="Usuário")
    db_password = models.CharField(max_length=200, blank=True, verbose_name="Senha")
    sql_query = models.TextField(blank=True, verbose_name="Query SQL")

    def __str__(self):
        # Exibe assim no select: "SQL - Clientes VIP"
        prefixo = "SQL" if self.tipo_filtro == 'sql' else "Planilha"
        return f"{prefixo} - {self.nome}"

    def clean(self):
        """Validação para garantir integridade dos dados do filtro"""
        if self.tipo_filtro == 'sql' and not self.sql_query:
            raise ValidationError("Para filtros SQL, a Query é obrigatória.")
        # Nota: Na edição, o arquivo pode vir vazio se já existir um salvo,
        # então validamos arquivo apenas na criação ou via form.


# ==============================================================================
# 3. CAMPANHA (O Agrupador)
# ==============================================================================
class Campanha(AuditoriaModel):
    FREQUENCIA_CHOICES = [
        ('imediata', 'Imediata (Apenas uma vez)'),
        ('diaria', 'Diária (Todos os dias)'),
        ('semanal', 'Semanal (A cada 7 dias)'),
        ('mensal', 'Mensal (A cada mês)'),
    ]

    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('ativa', 'Ativa'),
        ('pausada', 'Pausada'),
        ('concluida', 'Concluída'),
        ('cancelada', 'Cancelada'),
    ]

    nome = models.CharField(max_length=200)
    assunto = models.CharField(max_length=200)
    data_inicio = models.DateField(verbose_name="Data Início")
    data_fim = models.DateField(null=True, blank=True, verbose_name="Data Fim")
    frequencia = models.CharField(max_length=20, choices=FREQUENCIA_CHOICES, default='imediata')

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pendente',
        verbose_name="Status da Campanha"
    )

    def __str__(self):
        return self.nome

    # --- Propriedades de Cálculo (Lógica de Negócio) ---

    @property
    def total_enviado(self):
        return self.historico.filter(status='sucesso').count()

    @property
    def total_previsto(self):
        if self.frequencia == 'imediata': return 1
        if not self.data_fim: return "Indeterminado"

        delta = self.data_fim - self.data_inicio
        dias = delta.days
        if dias < 0: return 0

        if self.frequencia == 'diaria': return dias + 1
        if self.frequencia == 'semanal': return (dias // 7) + 1
        if self.frequencia == 'mensal':
            meses = (self.data_fim.year - self.data_inicio.year) * 12 + self.data_fim.month - self.data_inicio.month
            return meses + 1
        return 0

    @property
    def progresso_formatado(self):
        previsto = self.total_previsto
        enviado = self.total_enviado
        if previsto == "Indeterminado":
            return f"{enviado} enviados (Contínuo)"
        return f"{enviado} de {previsto} enviados"


# ==============================================================================
# 4. PUBLICAÇÃO (A Ação de Envio)
# ==============================================================================
class Publicacao(AuditoriaModel):
    TIPO_PUB_CHOICES = [
        ('email', 'E-mail'),
        ('sms', 'SMS'),
    ]

    STATUS_PUB_CHOICES = [
        (True, 'Ativo'),
        (False, 'Inativo'),
    ]

    campanha = models.ForeignKey(Campanha, on_delete=models.CASCADE, related_name='publicacoes')

    # RELAÇÃO IMPORTANTE: Agora selecionamos um filtro da biblioteca!
    # on_delete=PROTECT impede deletar um filtro se ele estiver sendo usado em uma campanha
    filtro = models.ForeignKey(FiltroFonte, on_delete=models.PROTECT, verbose_name="Filtro de Destinatários")

    tipo_publicacao = models.CharField(max_length=20, choices=TIPO_PUB_CHOICES, verbose_name="Canal")
    conteudo = models.TextField(verbose_name="Conteúdo da Mensagem")
    
    imagem = models.ImageField(upload_to='publicacoes/', null=True, blank=True, verbose_name="Imagem (apenas E-mail)")
    link = models.URLField(null=True, blank=True, verbose_name="Link de Ação (apenas E-mail)")

    status = models.BooleanField(
        choices=STATUS_PUB_CHOICES,
        default=True,
        verbose_name="Status da Publicação"
    )

    class Meta:
        verbose_name = "Publicação"
        verbose_name_plural = "Publicações"
        # Garante apenas 1 Email e 1 SMS por campanha (Regra de Negócio)
        unique_together = ('campanha', 'tipo_publicacao')

    def __str__(self):
        return f"{self.get_tipo_publicacao_display()} - {self.campanha.nome}"


# ==============================================================================
# 5. HISTÓRICO DE EXECUÇÃO (Logs)
# ==============================================================================
class HistoricoExecucao(models.Model):
    STATUS_EXEC_CHOICES = [
        ('sucesso', 'Sucesso'),
        ('falha', 'Falha'),
        ('pendente', 'Pendente'),
        ('processando', 'Processando')
    ]

    campanha = models.ForeignKey(Campanha, on_delete=models.CASCADE, related_name='historico')
    data_execucao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_EXEC_CHOICES)

    # Snapshot: Grava como a campanha estava configurada na hora que rodou
    frequencia_snapshot = models.CharField(max_length=20, choices=Campanha.FREQUENCIA_CHOICES, null=True, blank=True)

    detalhes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Log {self.campanha.nome} - {self.data_execucao}"
