from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Resource
from .forms import ResourceForm


class ResourceListView(ListView):
    """Dashboard view - displays all resources in a table."""
    model = Resource
    template_name = 'core/resource_list.html'
    context_object_name = 'resources'


class ResourceCreateView(CreateView):
    """Create a new resource."""
    model = Resource
    form_class = ResourceForm
    template_name = 'core/resource_form.html'
    success_url = reverse_lazy('resource-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = 'Add New Resource'
        context['button_text'] = 'Create Resource'
        return context


class ResourceUpdateView(UpdateView):
    """Update an existing resource."""
    model = Resource
    form_class = ResourceForm
    template_name = 'core/resource_form.html'
    success_url = reverse_lazy('resource-list')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form_title'] = f'Edit: {self.object.title}'
        context['button_text'] = 'Update Resource'
        return context


class ResourceDeleteView(DeleteView):
    """Delete a resource with confirmation."""
    model = Resource
    template_name = 'core/resource_confirm_delete.html'
    success_url = reverse_lazy('resource-list')
