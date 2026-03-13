from django.core.management.base import BaseCommand
from faker import Faker
from hangarin.models import Task, SubTask, Note, Priority, Category
from django.utils import timezone


class Command(BaseCommand):

    def handle(self, *args, **kwargs):

        fake = Faker()

        for _ in range(20):

            task = Task.objects.create(
                title=fake.sentence(nb_words=5),
                description=fake.paragraph(nb_sentences=3),
                status=fake.random_element(
                    elements=["Pending", "In Progress", "Completed"]
                ),
                deadline=timezone.make_aware(fake.date_time_this_month()),
                priority=Priority.objects.order_by("?").first(),
                category=Category.objects.order_by("?").first()
            )

            for i in range(3):
                SubTask.objects.create(
                    task=task,
                    title=fake.sentence(nb_words=4),
                    status=fake.random_element(
                        elements=["Pending", "In Progress", "Completed"]
                    )
                )

            Note.objects.create(
                task=task,
                content=fake.paragraph()
            )