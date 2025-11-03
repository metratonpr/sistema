from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Marca, Modelo, Veiculo

# Views para Marca
class MarcaListView(ListView):
    model = Marca
    template_name = 'veiculos/marca_list.html'
    context_object_name = 'marcas'
    paginate_by = 10

class MarcaDetailView(DetailView):
    model = Marca
    template_name = 'veiculos/marca_detail.html'
    context_object_name = 'marca'

class MarcaCreateView(CreateView):
    model = Marca
    template_name = 'veiculos/marca_form.html'
    fields = ['nome']
    success_url = reverse_lazy('veiculos:marca_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Marca criada com sucesso!')
        return super().form_valid(form)

class MarcaUpdateView(UpdateView):
    model = Marca
    template_name = 'veiculos/marca_form.html'
    fields = ['nome']
    success_url = reverse_lazy('veiculos:marca_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Marca atualizada com sucesso!')
        return super().form_valid(form)

class MarcaDeleteView(DeleteView):
    model = Marca
    template_name = 'veiculos/marca_confirm_delete.html'
    success_url = reverse_lazy('veiculos:marca_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Marca excluída com sucesso!')
        return super().delete(request, *args, **kwargs)

# Views para Modelo
class ModeloListView(ListView):
    model = Modelo
    template_name = 'veiculos/modelo_list.html'
    context_object_name = 'modelos'
    paginate_by = 10

class ModeloDetailView(DetailView):
    model = Modelo
    template_name = 'veiculos/modelo_detail.html'
    context_object_name = 'modelo'

class ModeloCreateView(CreateView):
    model = Modelo
    template_name = 'veiculos/modelo_form.html'
    fields = ['nome', 'marca']
    success_url = reverse_lazy('veiculos:modelo_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Modelo criado com sucesso!')
        return super().form_valid(form)

class ModeloUpdateView(UpdateView):
    model = Modelo
    template_name = 'veiculos/modelo_form.html'
    fields = ['nome', 'marca']
    success_url = reverse_lazy('veiculos:modelo_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Modelo atualizado com sucesso!')
        return super().form_valid(form)

class ModeloDeleteView(DeleteView):
    model = Modelo
    template_name = 'veiculos/modelo_confirm_delete.html'
    success_url = reverse_lazy('veiculos:modelo_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Modelo excluído com sucesso!')
        return super().delete(request, *args, **kwargs)

# Views para Veiculo
class VeiculoListView(ListView):
    model = Veiculo
    template_name = 'veiculos/veiculo_list.html'
    context_object_name = 'veiculos'
    paginate_by = 10

class VeiculoDetailView(DetailView):
    model = Veiculo
    template_name = 'veiculos/veiculo_detail.html'
    context_object_name = 'veiculo'

class VeiculoCreateView(CreateView):
    model = Veiculo
    template_name = 'veiculos/veiculo_form.html'
    fields = ['placa', 'renvam', 'ano', 'modelo']
    success_url = reverse_lazy('veiculos:veiculo_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Veículo criado com sucesso!')
        return super().form_valid(form)

class VeiculoUpdateView(UpdateView):
    model = Veiculo
    template_name = 'veiculos/veiculo_form.html'
    fields = ['placa', 'renvam', 'ano', 'modelo']
    success_url = reverse_lazy('veiculos:veiculo_list')
    
    def form_valid(self, form):
        messages.success(self.request, 'Veículo atualizado com sucesso!')
        return super().form_valid(form)

class VeiculoDeleteView(DeleteView):
    model = Veiculo
    template_name = 'veiculos/veiculo_confirm_delete.html'
    success_url = reverse_lazy('veiculos:veiculo_list')
    
    def delete(self, request, *args, **kwargs):
        messages.success(self.request, 'Veículo excluído com sucesso!')
        return super().delete(request, *args, **kwargs)
