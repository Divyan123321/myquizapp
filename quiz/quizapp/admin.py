from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
# Register your models here.
from .models import Question, Choice

class ChoiceInline(admin.TabularInline):
    model=Choice
    extra = 3
    min_num=1
    max_num=10

class QuestionAdmin(ImportExportModelAdmin):
    list_display = ('text', 'created_at')  # show these columns in question list
    search_fields = ('text',)  # add search bar in admin
    inlines = [ChoiceInline]  # 🔥 This connects the two models visually


class ChoiceAdmin(ImportExportModelAdmin):
    list_display=('text', 'question', 'is_correct')
    search_fields=('text',)


admin.site.register(Question, QuestionAdmin)
admin.site.register(Choice, ChoiceAdmin)