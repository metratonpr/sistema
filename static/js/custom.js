// Sistema de Veículos - JavaScript Customizado

document.addEventListener('DOMContentLoaded', function() {
    
    // Inicializar tooltips do Bootstrap
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Inicializar popovers do Bootstrap
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-hide alerts após 5 segundos
    setTimeout(function() {
        const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
        alerts.forEach(function(alert) {
            const closeButton = alert.querySelector('.btn-close');
            if (closeButton) {
                closeButton.click();
            }
        });
    }, 5000);

    // Confirmar ações de delete
    const deleteLinks = document.querySelectorAll('a[href*="delete"], .btn[onclick*="delete"]');
    deleteLinks.forEach(function(element) {
        element.addEventListener('click', function(e) {
            const confirmMessage = 'Tem certeza que deseja excluir este item? Esta ação não pode ser desfeita.';
            if (!confirm(confirmMessage)) {
                e.preventDefault();
                e.stopPropagation();
                return false;
            }
        });
    });

    // Função para formatação de placas de veículos
    function formatarPlaca(input) {
        let valor = input.value.replace(/[^\w]/g, '').toUpperCase();
        
        if (valor.length <= 7) {
            // Formato antigo: AAA-9999
            valor = valor.replace(/^([A-Z]{0,3})([0-9]{0,4}).*/, '$1-$2');
        } else {
            // Formato Mercosul: AAA9A99
            valor = valor.replace(/^([A-Z]{0,3})([0-9]{0,1})([A-Z]{0,1})([0-9]{0,2}).*/, '$1$2$3$4');
        }
        
        input.value = valor;
    }

    // Aplicar formatação de placa em campos específicos
    const placaInputs = document.querySelectorAll('input[name*="placa"], #id_placa');
    placaInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            formatarPlaca(this);
        });
        
        input.addEventListener('blur', function() {
            validatePlaca(this);
        });
    });

    // Validação de placa
    function validatePlaca(input) {
        const valor = input.value.replace(/[^\w]/g, '');
        const formatoAntigo = /^[A-Z]{3}[0-9]{4}$/;
        const formatoMercosul = /^[A-Z]{3}[0-9]{1}[A-Z]{1}[0-9]{2}$/;
        
        if (valor && !formatoAntigo.test(valor) && !formatoMercosul.test(valor)) {
            input.classList.add('is-invalid');
            showToast('Formato de placa inválido', 'warning');
        } else {
            input.classList.remove('is-invalid');
            input.classList.add('is-valid');
        }
    }

    // Sistema de notificações toast
    function showToast(message, type = 'info') {
        const toastContainer = document.getElementById('toast-container') || createToastContainer();
        
        const toastHtml = `
            <div class="toast align-items-center text-white bg-${type} border-0" role="alert">
                <div class="d-flex">
                    <div class="toast-body">
                        ${message}
                    </div>
                    <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
                </div>
            </div>
        `;
        
        toastContainer.insertAdjacentHTML('beforeend', toastHtml);
        const toastElement = toastContainer.lastElementChild;
        const toast = new bootstrap.Toast(toastElement);
        toast.show();
        
        // Remove o toast do DOM após ser ocultado
        toastElement.addEventListener('hidden.bs.toast', function() {
            toastElement.remove();
        });
    }

    function createToastContainer() {
        const container = document.createElement('div');
        container.id = 'toast-container';
        container.className = 'toast-container position-fixed bottom-0 end-0 p-3';
        container.style.zIndex = '1055';
        document.body.appendChild(container);
        return container;
    }

    // Filtros de tabela em tempo real
    const searchInputs = document.querySelectorAll('.table-search');
    searchInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const table = this.closest('.card').querySelector('table tbody');
            const rows = table.querySelectorAll('tr');
            
            rows.forEach(function(row) {
                const text = row.textContent.toLowerCase();
                row.style.display = text.includes(searchTerm) ? '' : 'none';
            });
        });
    });

    // Máscara para campos RENAVAM
    const renavamInputs = document.querySelectorAll('input[name*="renvam"], #id_renvam');
    renavamInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            this.value = this.value.replace(/\D/g, '');
            if (this.value.length > 11) {
                this.value = this.value.substring(0, 11);
            }
        });
    });

    // Validação de ano
    const anoInputs = document.querySelectorAll('input[name*="ano"], #id_ano');
    anoInputs.forEach(function(input) {
        input.addEventListener('input', function() {
            const ano = parseInt(this.value);
            const anoAtual = new Date().getFullYear();
            
            if (ano && (ano < 1900 || ano > anoAtual + 1)) {
                this.classList.add('is-invalid');
                showToast('Ano deve estar entre 1900 e ' + (anoAtual + 1), 'warning');
            } else {
                this.classList.remove('is-invalid');
                this.classList.add('is-valid');
            }
        });
    });

    // Smooth scrolling para links âncora
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Loading state para formulários
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', function() {
            const submitBtn = form.querySelector('button[type="submit"], input[type="submit"]');
            if (submitBtn) {
                submitBtn.disabled = true;
                const originalText = submitBtn.textContent;
                submitBtn.innerHTML = '<span class="loading"></span> Processando...';
                
                // Restaurar estado após 30 segundos (timeout)
                setTimeout(function() {
                    submitBtn.disabled = false;
                    submitBtn.textContent = originalText;
                }, 30000);
            }
        });
    });

    // Contador de caracteres para campos de texto
    const textareas = document.querySelectorAll('textarea[maxlength]');
    textareas.forEach(function(textarea) {
        const maxLength = textarea.getAttribute('maxlength');
        const counter = document.createElement('small');
        counter.className = 'text-muted float-end';
        textarea.parentNode.appendChild(counter);
        
        function updateCounter() {
            const remaining = maxLength - textarea.value.length;
            counter.textContent = `${textarea.value.length}/${maxLength} caracteres`;
            counter.style.color = remaining < 10 ? '#dc3545' : '#6c757d';
        }
        
        textarea.addEventListener('input', updateCounter);
        updateCounter();
    });

    // Expansão de cards clicáveis
    const expandableCards = document.querySelectorAll('.card[data-expandable="true"]');
    expandableCards.forEach(function(card) {
        card.style.cursor = 'pointer';
        card.addEventListener('click', function() {
            const cardBody = card.querySelector('.card-body');
            cardBody.classList.toggle('collapsed');
        });
    });

    console.log('Sistema de Veículos JS carregado com sucesso!');
});

// Função global para refresh de página com loading
function refreshPage() {
    const overlay = document.createElement('div');
    overlay.className = 'position-fixed top-0 start-0 w-100 h-100 d-flex justify-content-center align-items-center';
    overlay.style.backgroundColor = 'rgba(0,0,0,0.5)';
    overlay.style.zIndex = '9999';
    overlay.innerHTML = '<div class="text-white text-center"><div class="loading mb-3"></div><h5>Atualizando...</h5></div>';
    
    document.body.appendChild(overlay);
    location.reload();
}

// Função global para exportar dados
function exportTable(tableId, filename = 'dados') {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    for (let i = 0; i < rows.length; i++) {
        const row = [];
        const cols = rows[i].querySelectorAll('td, th');
        
        for (let j = 0; j < cols.length; j++) {
            row.push(cols[j].innerText);
        }
        csv.push(row.join(','));
    }
    
    const csvFile = new Blob([csv.join('\n')], { type: 'text/csv' });
    const downloadLink = document.createElement('a');
    downloadLink.download = filename + '.csv';
    downloadLink.href = window.URL.createObjectURL(csvFile);
    downloadLink.style.display = 'none';
    document.body.appendChild(downloadLink);
    downloadLink.click();
    document.body.removeChild(downloadLink);
}
