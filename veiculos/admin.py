from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Marca, Modelo, Veiculo

# Register your models here.

@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'total_modelos', 'total_veiculos')
    search_fields = ('nome',)
    list_filter = ('nome',)
    ordering = ('nome',)
    
    fieldsets = (
        ('Informações da Marca', {
            'fields': ('nome',),
            'description': 'Dados básicos da marca de veículos.'
        }),
    )
    
    def total_modelos(self, obj):
        count = obj.modelos.count()
        if count > 0:
            url = reverse('admin:veiculos_modelo_changelist') + f'?marca__id__exact={obj.id}'
            return format_html('<a href="{}">{} modelo(s)</a>', url, count)
        return '0 modelos'
    total_modelos.short_description = 'Total de Modelos'
    
    def total_veiculos(self, obj):
        count = sum(modelo.veiculos.count() for modelo in obj.modelos.all())
        if count > 0:
            return format_html('<strong>{} veículo(s)</strong>', count)
        return '0 veículos'
    total_veiculos.short_description = 'Total de Veículos'


@admin.register(Modelo)
class ModeloAdmin(admin.ModelAdmin):
    list_display = ('nome', 'marca', 'total_veiculos', 'link_marca')
    list_filter = ('marca', 'marca__nome')
    search_fields = ('nome', 'marca__nome')
    ordering = ('marca__nome', 'nome')
    autocomplete_fields = ('marca',)
    
    fieldsets = (
        ('Informações do Modelo', {
            'fields': ('nome', 'marca'),
            'description': 'Dados do modelo de veículo.'
        }),
    )
    
    def total_veiculos(self, obj):
        count = obj.veiculos.count()
        if count > 0:
            url = reverse('admin:veiculos_veiculo_changelist') + f'?modelo__id__exact={obj.id}'
            return format_html('<a href="{}">{} veículo(s)</a>', url, count)
        return '0 veículos'
    total_veiculos.short_description = 'Total de Veículos'
    
    def link_marca(self, obj):
        url = reverse('admin:veiculos_marca_change', args=[obj.marca.id])
        return format_html('<a href="{}">Ver Marca</a>', url)
    link_marca.short_description = 'Ver Marca'


@admin.register(Veiculo)
class VeiculoAdmin(admin.ModelAdmin):
    list_display = ('placa', 'modelo', 'marca_display', 'ano', 'renvam', 'status_veiculo')
    list_filter = ('ano', 'modelo__marca', 'modelo')
    search_fields = ('placa', 'renvam', 'modelo__nome', 'modelo__marca__nome')
    ordering = ('-ano', 'placa')
    autocomplete_fields = ('modelo',)
    list_per_page = 25
    
    fieldsets = (
        ('Informações do Veículo', {
            'fields': ('placa', 'renvam', 'ano'),
            'description': 'Dados básicos do veículo.'
        }),
        ('Modelo e Marca', {
            'fields': ('modelo',),
            'description': 'Modelo e marca do veículo.'
        }),
    )
    
    def marca_display(self, obj):
        return obj.modelo.marca.nome
    marca_display.short_description = 'Marca'
    marca_display.admin_order_field = 'modelo__marca__nome'
    
    def status_veiculo(self, obj):
        from datetime import datetime
        ano_atual = datetime.now().year
        idade = ano_atual - obj.ano
        
        if idade <= 3:
            color = 'green'
            status = 'Novo'
        elif idade <= 10:
            color = 'orange'
            status = 'Seminovo'
        else:
            color = 'red'
            status = 'Antigo'
            
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            color, status
        )
    status_veiculo.short_description = 'Status'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('modelo__marca')


# Configurações adicionais do admin
admin.site.site_header = "Sistema de Veículos - Administração"
admin.site.site_title = "Admin Veículos"
admin.site.index_title = "Painel de Controle - Veículos"
