from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.contrib import messages
from .models import Campanha, Publicacao, FiltroFonte, HistoricoExecucao
from .forms import CampanhaForm, PublicacaoForm, FiltroFonteForm

# ==============================================================================
# MIXINS
# ==============================================================================
class AuditoriaViewMixin:
    """Mixin to automatically set created_by and updated_by fields."""
    def form_valid(self, form):
        # Check if this is a create operation (no pk yet) or update (has pk)
        if form.instance.pk is None:  # Create
            if self.request.user.is_authenticated:
                form.instance.created_by = self.request.user
            else:
                form.instance.created_by = None  # Sistema
        
        # Always update the updated_by field
        if self.request.user.is_authenticated:
            form.instance.updated_by = self.request.user
        else:
            form.instance.updated_by = None  # Sistema
            
        return super().form_valid(form)

# ==============================================================================
# CAMPANHA VIEWS
# ==============================================================================
class CampanhaListView(ListView):
    model = Campanha
    template_name = 'core/campanha_list.html'
    context_object_name = 'campanhas'
    ordering = ['-created_at']

class CampanhaCreateView(AuditoriaViewMixin, CreateView):
    model = Campanha
    form_class = CampanhaForm
    template_name = 'core/campanha_form.html'
    success_url = reverse_lazy('campanha_list')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Nova Campanha'
        return context

class CampanhaUpdateView(AuditoriaViewMixin, UpdateView):
    model = Campanha
    form_class = CampanhaForm
    template_name = 'core/campanha_form.html'

    def dispatch(self, request, *args, **kwargs):
        campanha = self.get_object()
        if campanha.status == 'ativa':
            messages.error(request, "Não é possível editar uma campanha ativa. Pause a campanha primeiro.")
            return redirect('campanha_detail', pk=campanha.pk)
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar Campanha'
        return context
    
    def get_success_url(self):
        return reverse('campanha_detail', kwargs={'pk': self.object.pk})

class CampanhaDeleteView(DeleteView):
    model = Campanha
    template_name = 'core/campanha_confirm_delete.html' # We might need to create this or use a modal
    success_url = reverse_lazy('campanha_list')

    # Optional: Skip confirm page and do it via POST only if requested, but standard is confirm page.
    # For simplicity in this prompt, I'll assume standard confirm page or I'll handle it in the list template with a modal?
    # The prompt asks for "excluir campanha", implies a view. I'll stick to standard DeleteView.

class CampanhaDetailView(DetailView):
    model = Campanha
    template_name = 'core/campanha_detail.html'
    context_object_name = 'campanha'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['publicacoes'] = self.object.publicacoes.all()
        context['historico'] = self.object.historico.all().order_by('-data_execucao')
        return context

# ==============================================================================
# PUBLICACAO VIEWS (Nested)
# ==============================================================================
class PublicacaoCreateView(AuditoriaViewMixin, CreateView):
    model = Publicacao
    form_class = PublicacaoForm
    template_name = 'core/publicacao_form.html'

    def dispatch(self, request, *args, **kwargs):
        self.campanha = get_object_or_404(Campanha, pk=kwargs['campanha_id'])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        form.instance.campanha = self.campanha
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['campanha'] = self.campanha
        context['titulo'] = 'Nova Publicação'
        return context

    def get_success_url(self):
        return reverse('campanha_detail', kwargs={'pk': self.campanha.pk})

class PublicacaoUpdateView(AuditoriaViewMixin, UpdateView):
    model = Publicacao
    form_class = PublicacaoForm
    template_name = 'core/publicacao_form.html'
    pk_url_kwarg = 'pk'

    def dispatch(self, request, *args, **kwargs):
        self.campanha = get_object_or_404(Campanha, pk=kwargs['campanha_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        # Ensure publicacao belongs to campanha
        return super().get_queryset().filter(campanha=self.campanha)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['campanha'] = self.campanha
        context['titulo'] = 'Editar Publicação'
        return context

    def get_success_url(self):
        return reverse('campanha_detail', kwargs={'pk': self.campanha.pk})

class PublicacaoDeleteView(DeleteView):
    model = Publicacao
    template_name = 'core/publicacao_confirm_delete.html'
    
    def dispatch(self, request, *args, **kwargs):
        self.campanha = get_object_or_404(Campanha, pk=kwargs['campanha_id'])
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        return super().get_queryset().filter(campanha=self.campanha)

    def get_success_url(self):
        return reverse('campanha_detail', kwargs={'pk': self.campanha.pk})

# ==============================================================================
# FILTRO FONTE VIEWS
# ==============================================================================
class FiltroFonteListView(ListView):
    model = FiltroFonte
    template_name = 'core/filtro_list.html'
    context_object_name = 'filtros'

class FiltroFonteCreateView(AuditoriaViewMixin, CreateView):
    model = FiltroFonte
    form_class = FiltroFonteForm
    template_name = 'core/filtro_form.html'
    success_url = reverse_lazy('filtro_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Novo Filtro'
        return context

class FiltroFonteUpdateView(AuditoriaViewMixin, UpdateView):
    model = FiltroFonte
    form_class = FiltroFonteForm
    template_name = 'core/filtro_form.html'
    success_url = reverse_lazy('filtro_list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['titulo'] = 'Editar Filtro'
        return context

class FiltroFonteDeleteView(DeleteView):
    model = FiltroFonte
    template_name = 'core/filtro_confirm_delete.html'
    success_url = reverse_lazy('filtro_list')

# ==============================================================================
# ACTIONS (Functional Views)
# ==============================================================================
from django.utils import timezone

def activate_campanha(request, pk):
    campanha = get_object_or_404(Campanha, pk=pk)
    today = timezone.now().date()
    
    # Validation
    if not (campanha.data_inicio <= today):
        messages.error(request, "A campanha não pode ser ativada antes da data de início.")
        return redirect('campanha_detail', pk=pk)
        
    if campanha.data_fim and campanha.data_fim < today:
        messages.error(request, "A campanha já expirou.")
        return redirect('campanha_detail', pk=pk)
        
    if not campanha.publicacoes.exists():
        messages.error(request, "A campanha precisa ter pelo menos uma publicação para ser ativada.")
        return redirect('campanha_detail', pk=pk)

    # Activate
    campanha.status = 'ativa'
    campanha.save()
    
    # Activate all publications
    campanha.publicacoes.update(status=True)
    
    messages.success(request, "Campanha ativada com sucesso!")
    return redirect('campanha_detail', pk=pk)

def deactivate_campanha(request, pk):
    campanha = get_object_or_404(Campanha, pk=pk)
    
    campanha.status = 'pausada'
    campanha.save()
    
    # Deactivate all publications
    campanha.publicacoes.update(status=False)
    
    messages.success(request, "Campanha pausada com sucesso!")
    return redirect('campanha_detail', pk=pk)

def toggle_publicacao_status(request, pk):
    publicacao = get_object_or_404(Publicacao, pk=pk)
    publicacao.status = not publicacao.status
    publicacao.save()
    
    status_msg = "ativada" if publicacao.status else "desativada"
    messages.success(request, f"Publicação {status_msg} com sucesso!")
    return redirect('campanha_detail', pk=publicacao.campanha.pk)

# ==============================================================================
# HISTORICO VIEWS
# ==============================================================================
class HistoricoListView(ListView):
    model = HistoricoExecucao
    template_name = 'core/historico_list.html'
    context_object_name = 'historicos'
    paginate_by = 50
    
    def get_queryset(self):
        queryset = super().get_queryset().order_by('-data_execucao')
        campanha_id = self.request.GET.get('campanha_id')
        if campanha_id:
            queryset = queryset.filter(campanha_id=campanha_id)
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        campanha_id = self.request.GET.get('campanha_id')
        if campanha_id:
            context['campanha'] = get_object_or_404(Campanha, pk=campanha_id)
        return context
