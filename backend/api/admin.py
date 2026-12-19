from django.contrib import admin
from .models import TFC
from django.utils.html import format_html


@admin.register(TFC)
class TFCAdmin(admin.ModelAdmin):

    list_display = (
        'titulo',
        'autor_nome',
        'download_link'
    )

    def download_link(self, obj):

        if obj.arquivo:

            return format_html(
                '<a href="{}" target="_blank">Baixar</a>',
                obj.arquivo.url
        )

        return "Sem ficheiro"
    download_link.short_description = "Download"

