from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from Home.models import Blog


class Command(BaseCommand):
    help = 'Backfill Blog.author from author_name. Creates users for unmatched names.'

    def handle(self, *args, **options):
        User = get_user_model()
        created = 0
        linked = 0
        skipped = 0

        qs = Blog.objects.filter(author__isnull=True).exclude(author_name__isnull=True).exclude(author_name__exact='')
        for b in qs:
            name = b.author_name.strip()
            if not name:
                skipped += 1
                continue
            try:
                user = User.objects.get(username=name)
                b.author = user
                b.save()
                linked += 1
            except User.DoesNotExist:
                # create a user with unusable password
                user = User.objects.create(username=name)
                try:
                    user.set_unusable_password()
                    user.save()
                    b.author = user
                    b.save()
                    created += 1
                except Exception as e:
                    self.stdout.write(self.style.WARNING(f"Failed to create user for '{name}': {e}"))
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f"Backfill complete: linked={linked}, created={created}, skipped={skipped}"))
