from django.contrib import admin
from .models import (
    Compend,
    AtxCatalog,
    MkbCatalog,
    ClinrecContent,
    CongrContent,
    HistoryContent,
    AdvntgsContent,
    HteContent,
)


@admin.register(Compend)
class CompendAdmin(admin.ModelAdmin):
    list_display = ("atc_code_u", "inn_ru", "icd10_code_u", "grname_short", "grname_long", "gr_sort", "atc_lev2_and_gr_sort", "atc_lev2")
    search_fields = ("atc_code_u", "inn_ru", "icd10_code_u")


@admin.register(AtxCatalog)
class AtxCatalogAdmin(admin.ModelAdmin):
    list_display = ("atc_code_u", "atc_name_ru", "atc_name_en", "atc_name_br", "atc_level", "inn_ru", "inn_en", "inn_ru_u")
    search_fields = ("atc_code_u", "atc_name_ru", "inn_ru")


@admin.register(MkbCatalog)
class MkbCatalogAdmin(admin.ModelAdmin):
    list_display = ("icd10_code_u", "icd10_u_name", "icd10_u_shortname")
    search_fields = ("icd10_code_u", "icd10_u_name")


@admin.register(ClinrecContent)
class ClinrecContentAdmin(admin.ModelAdmin):
    list_display = ("atc_code_u", "id_cr", "cr_name", "indication_as_cr", "icd10_code_u", "line_therapy")
    search_fields = ("atc_code_u", "icd10_code_u", "cr_name")


@admin.register(CongrContent)
class CongrContentAdmin(admin.ModelAdmin):
    list_display = ("atc_code_u", "presntn_title_ru", "presntn_author", "event_year", "icd10_code_u")
    search_fields = ("atc_code_u", "icd10_code_u", "presntn_title_ru")


@admin.register(HistoryContent)
class HistoryContentAdmin(admin.ModelAdmin):
    list_display = ("atc_code_u", "first_year", "indication_as_history", "icd10_code_u", "key_trial")
    search_fields = ("atc_code_u", "icd10_code_u")


@admin.register(AdvntgsContent)
class AdvntgsContentAdmin(admin.ModelAdmin):
    list_display = ("atc_code_u", "id_brand_product", "lek_form", "manufctr", "indication_as_adv", "icd10_code_u")
    search_fields = ("atc_code_u", "icd10_code_u", "id_brand_product")


@admin.register(HteContent)
class HteContentAdmin(admin.ModelAdmin):
    list_display = ("icd10_code_u", "atc_code_u", "atc_code_u_1", "outcome1", "fit_y_n", "ate")
    search_fields = ("atc_code_u", "icd10_code_u")
    