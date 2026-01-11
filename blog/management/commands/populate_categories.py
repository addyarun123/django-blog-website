from typing import Any
from blog.models import Category
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'this command inserts category data'

    def handle(self, *args: Any , **options: Any):

        # delete existing data
        Category.objects.all().delete()

        categories=[
            'Programming',
            'AI & Tools',
            'Career',
            'Tech Updates',
            'Problem Solving',
        ]
         

        for category_name in categories:
            Category.objects.create(name=category_name)
        
        self.stdout.write(self.style.SUCCESS("completed inserting Data"))
