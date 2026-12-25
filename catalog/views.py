from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy, reverse
from django.views import View
from django.views.generic import TemplateView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic.edit import _ModelFormT

from catalog.forms import ProductForm
from catalog.models import Product, Contact


# Create your views here.
class HomeView(TemplateView):
    template_name = 'catalog/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        latest_products = Product.objects.order_by('-created_at')[:5]
        print(latest_products)

        context['products'] = latest_products

        return context


class ContactsView(View):
    model = Contact

    def get(self, request, *args, **kwargs):
        contact = Contact.objects.get(id=1)
        return HttpResponse(str(contact))

    def post(self, request, *args, **kwargs):
        name = request.POST.get('name')
        return HttpResponse(f"Спасибо, {name}! Сообщение получено.")


class ProductDetailView(LoginRequiredMixin, DetailView):
    model = Product
    template_name = 'catalog/product_detail.html'
    context_object_name = 'product'


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'

    def form_valid(self, form: _ModelFormT) -> HttpResponse:
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ProductUpdateView(LoginRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'catalog/product_form.html'

    def get_queryset(self):
        return Product.objects.filter(owner=self.request.user)

    def get_success_url(self):
        return reverse('catalog:product_detail', kwargs={'pk': self.object.pk})


class ProductDeleteView(LoginRequiredMixin, DeleteView):
    model = Product
    template_name = 'catalog/product_confirm_delete.html'
    success_url = reverse_lazy('catalog:home')

    def get_queryset(self):
        queryset = Product.objects.all()

        if self.request.user.has_perm('catalog.delete_product'):
            return queryset

        return queryset.filter(owner=self.request.user)


class ProductUnpublishView(LoginRequiredMixin, PermissionRequiredMixin, View):
    permission_required = 'catalog.can_unpublish_product'
    raise_exception = True

    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)

        product.is_published = False
        product.save(update_fields=['is_published'])

        return redirect('catalog:home')
