from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Создаёт группу модераторов продуктов и назначает разрешения'

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(
            name='Модератор продуктов'
        )

        can_unpublish_permissions = Permission.objects.get(codename='can_unpublish_product')
        delete_permissions = Permission.objects.get(codename='delete_product')

        group.permissions.add(can_unpublish_permissions, delete_permissions)

        self.stdout.write(
            self.style.SUCCESS(
                'Группа «Модератор продуктов» создана или обновлена. '
                'Разрешения назначены.'
            )
        )
