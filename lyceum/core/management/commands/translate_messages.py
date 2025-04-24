import os

from django.conf import settings
from django.core.management.base import BaseCommand
from googletrans import Translator
import polib


__all__ = ()


class Command(BaseCommand):
    help = "Автоматический перевод строк в .po файлах"

    def handle(self, *args, **options):
        translator = Translator()

        po_files = {
            lang_code: f"locale/{lang_code}/LC_MESSAGES/django.po"
            for lang_code, _ in settings.LANGUAGES
        }

        default_lang = settings.LANGUAGE_CODE.split("-")[0]

        for lang, po_file in po_files.items():
            if not os.path.exists(po_file):
                self.stdout.write(
                    self.style.ERROR(f"Файл {po_file} не найден"),
                )
                continue

            po = polib.pofile(po_file)

            for entry in po:
                if not entry.msgstr:
                    try:
                        translation = translator.translate(
                            entry.msgid,
                            dest=lang,
                            src=default_lang,
                        ).text
                        entry.msgstr = translation
                        self.stdout.write(
                            self.style.SUCCESS(
                                f"Переведено: {entry.msgid} -> {translation}",
                            ),
                        )
                    except Exception as e:
                        self.stdout.write(
                            self.style.ERROR(
                                f"Ошибка перевода {entry.msgid}: {str(e)}",
                            ),
                        )

            po.save(po_file)
