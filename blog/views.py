# Create your views here.

from django.db.models import F
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin

from blog.models import BlogPost


class BlogPostListView(ListView):
    model = BlogPost
    template_name = 'blog/blogpost_list.html'
    context_object_name = 'posts'

    def get_queryset(self):
        return BlogPost.objects.filter(is_published=True)


class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = 'blog/blogpost_detail.html'
    context_object_name = 'post'

    def get_object(self, queryset=None):
        post = super().get_object(queryset)

        # отправка сообщения, если статья достигла 100 просмотров
        reached_100 = BlogPost.objects.filter(
            pk=post.pk,
            views_count=99
        ).update(
            views_count=F('views_count') + 1
        )

        if reached_100:
            send_mail(
                subject='Поздравляем! 100 просмотров!',
                message=f'Твоя статья "{post.title}" набрала 100 просмотров!',
                from_email=None,
                recipient_list=['твой_email@example.com'],
                fail_silently=False,
            )
        else:
            BlogPost.objects.filter(pk=post.pk).update(
                views_count=F('views_count') + 1
            )

        post.refresh_from_db()
        return post


class BlogPostCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = BlogPost
    template_name = 'blog/blogpost_form.html'
    fields = ['title', 'content', 'preview', 'is_published']
    success_url = reverse_lazy('blog:post_list')
    permission_required = 'blog.add_blogpost'
    raise_exception = True


class BlogPostUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = BlogPost
    template_name = 'blog/blogpost_form.html'
    fields = ['title', 'content', 'preview', 'is_published']
    permission_required = 'blog.change_blogpost'
    raise_exception = True

    def get_success_url(self):
        return reverse_lazy('blog:post_detail', kwargs={'pk': self.object.pk})


class BlogPostDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = BlogPost
    template_name = 'blog/blogpost_confirm_delete.html'
    success_url = reverse_lazy('blog:post_list')
    permission_required = 'blog.delete_blogpost'
    raise_exception = True
