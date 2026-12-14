from django.contrib import admin
from Anasite.models import Contact

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'email',
        'subject',
        'created_date',
    )

    search_fields = ('name', 'email')

    list_filter = ('created_date',)
