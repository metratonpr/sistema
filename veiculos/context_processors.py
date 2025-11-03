from django.contrib.admin.models import LogEntry
from django.contrib.contenttypes.models import ContentType
from datetime import datetime, timedelta
from .models import Veiculo, Marca, Modelo


def dashboard_context(request):
    """
    Context processor para fornecer dados do dashboard globalmente
    """
    if not request.path.startswith('/admin/'):
        return {}
    
    try:
        # Estatísticas básicas
        total_veiculos = Veiculo.objects.count()
        total_marcas = Marca.objects.count()
        total_modelos = Modelo.objects.count()
        
        # Veículos por status
        ano_atual = datetime.now().year
        veiculos_novos = Veiculo.objects.filter(ano__gte=ano_atual - 3).count()
        veiculos_seminovos = Veiculo.objects.filter(ano__lt=ano_atual - 3, ano__gte=ano_atual - 10).count()
        veiculos_antigos = Veiculo.objects.filter(ano__lt=ano_atual - 10).count()
        
        # Novos este mês
        inicio_mes = datetime.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        novos_este_mes = Veiculo.objects.filter(id__gte=1).count()  # Ajustar para data de criação se disponível
        
        # Top 5 marcas
        from django.db.models import Count
        top_marcas = Marca.objects.annotate(
            total_veiculos=Count('modelos__veiculos')
        ).order_by('-total_veiculos')[:5]
        
        top_marcas_labels = [marca.nome for marca in top_marcas]
        top_marcas_data = [marca.total_veiculos for marca in top_marcas]
        
        # Veículos recentes (últimos 10)
        veiculos_recentes = Veiculo.objects.select_related('modelo__marca').order_by('-id')[:10]
        
        # Atividades recentes do log do Django
        content_types = ContentType.objects.filter(
            app_label='veiculos'
        )
        
        atividades_recentes = LogEntry.objects.filter(
            content_type__in=content_types
        ).select_related('user', 'content_type').order_by('-action_time')[:10]
        
        # Processar atividades para exibição
        atividades_processadas = []
        for log in atividades_recentes:
            action_map = {
                1: 'Adicionou',  # ADDITION
                2: 'Modificou',  # CHANGE
                3: 'Excluiu',    # DELETION
            }
            
            acao = action_map.get(log.action_flag, 'Ação')
            modelo_nome = log.content_type.name.title()
            
            atividades_processadas.append({
                'acao': f'{acao} {modelo_nome}',
                'descricao': log.object_repr or 'Item sem nome',
                'usuario': log.user.get_full_name() or log.user.username,
                'data': log.action_time,
            })
        
        return {
            'total_veiculos': total_veiculos,
            'total_marcas': total_marcas,
            'total_modelos': total_modelos,
            'veiculos_novos': veiculos_novos,
            'veiculos_seminovos': veiculos_seminovos,
            'veiculos_antigos': veiculos_antigos,
            'novos_este_mes': novos_este_mes,
            'top_marcas_labels': top_marcas_labels,
            'top_marcas_data': top_marcas_data,
            'veiculos_recentes': veiculos_recentes,
            'atividades_recentes': atividades_processadas,
            'current_year': datetime.now().year,
        }
    except Exception as e:
        # Em caso de erro, retornar valores padrão
        return {
            'total_veiculos': 0,
            'total_marcas': 0,
            'total_modelos': 0,
            'veiculos_novos': 0,
            'veiculos_seminovos': 0,
            'veiculos_antigos': 0,
            'novos_este_mes': 0,
            'top_marcas_labels': [],
            'top_marcas_data': [],
            'veiculos_recentes': [],
            'atividades_recentes': [],
            'current_year': datetime.now().year,
        }
