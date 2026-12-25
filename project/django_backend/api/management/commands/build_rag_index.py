"""Management command to build/rebuild the RAG index.

Usage:
    python manage.py build_rag_index
"""
from django.core.management.base import BaseCommand
from api.rag import RAGEngine


class Command(BaseCommand):
    help = "Build or rebuild the RAG (Retrieval-Augmented Generation) index."

    def handle(self, *args, **options):
        self.stdout.write("Building RAG index...")

        engine = RAGEngine.get_instance()
        engine.rebuild()

        self.stdout.write(
            self.style.SUCCESS(
                f"RAG index built successfully: "
                f"{engine.doc_count} documents, "
                f"{engine.vocab_count} vocabulary terms."
            )
        )