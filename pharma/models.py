from django.db import models


class Compend(models.Model):
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    inn_ru = models.TextField(blank=True, null=True)
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)
    grname_short = models.TextField(blank=True, null=True)
    grname_long = models.TextField(blank=True, null=True)
    gr_sort = models.CharField(max_length=255, blank=True, null=True)
    atc_lev2_and_gr_sort = models.CharField(max_length=255, blank=True, null=True)
    atc_lev2 = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name = "Compend 30nov 11915"
        verbose_name_plural = "1. Compend 30nov 11915"


class AtxCatalog(models.Model):
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    atc_name_ru = models.TextField(blank=True, null=True)
    atc_name_en = models.TextField(blank=True, null=True)
    atc_name_br = models.TextField(blank=True, null=True)
    atc_level = models.CharField(max_length=255, blank=True, null=True)
    inn_ru = models.TextField(blank=True, null=True)
    inn_en = models.TextField(blank=True, null=True)
    inn_ru_u = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "ATX_31oct26"
        verbose_name_plural = "2. ATX_31oct26"


class MkbCatalog(models.Model):
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)
    icd10_u_name = models.TextField(blank=True, null=True)
    icd10_u_shortname = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "МКБ 4нояб26"
        verbose_name_plural = "3. МКБ 4нояб26"


class ClinrecContent(models.Model):
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    id_cr = models.CharField(max_length=255, blank=True, null=True)
    cr_name = models.TextField(blank=True, null=True)
    indication_as_cr = models.TextField(blank=True, null=True)
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)
    line_therapy = models.TextField(blank=True, null=True)
    regimens = models.TextField(blank=True, null=True)
    phenotypes = models.TextField(blank=True, null=True)
    combinations = models.TextField(blank=True, null=True)
    advantgs = models.TextField(blank=True, null=True)
    other_benefits = models.TextField(blank=True, null=True)
    citations = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "clinrec_content"
        verbose_name_plural = "4. clinrec_content"


class CongrContent(models.Model):
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    presntn_title_en = models.TextField(blank=True, null=True)
    presntn_title_ru = models.TextField(blank=True, null=True)
    presntn_author = models.TextField(blank=True, null=True)
    event_year = models.CharField(max_length=255, blank=True, null=True)
    indication_as_confrc = models.TextField(blank=True, null=True)
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)
    presntn_br = models.TextField(blank=True, null=True)
    presntn_long = models.TextField(blank=True, null=True)
    clin_conclus = models.TextField(blank=True, null=True)
    clin_conclus_ai = models.TextField(blank=True, null=True)
    congr_trends = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "congr_content"
        verbose_name_plural = "5. congr_content"


class HistoryContent(models.Model):
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    first_year = models.CharField(max_length=255, blank=True, null=True)
    indication_as_history = models.TextField(blank=True, null=True)
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)
    key_trial = models.TextField(blank=True, null=True)
    comparison = models.TextField(blank=True, null=True)
    trial_result_br = models.TextField(blank=True, null=True)
    link_pub = models.TextField(blank=True, null=True)
    comment_history = models.TextField(blank=True, null=True)
    history_details = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "history_content"
        verbose_name_plural = "6. history_content"


class AdvntgsContent(models.Model):
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    id_brand_product = models.TextField(blank=True, null=True)
    lek_form = models.TextField(blank=True, null=True)
    manufctr = models.TextField(blank=True, null=True)
    claim_content = models.TextField(blank=True, null=True)
    claim_comment = models.TextField(blank=True, null=True)
    indication_as_adv = models.TextField(blank=True, null=True)
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name = "advntgs_content"
        verbose_name_plural = "7. advntgs_content"


class HteContent(models.Model):
    icd10_code_u = models.CharField(max_length=255, blank=True, null=True)
    atc_code_u = models.CharField(max_length=255, blank=True, null=True)
    atc_code_u_1 = models.TextField(blank=True, null=True)
    outcome1 = models.TextField(blank=True, null=True)
    fit_y_n = models.TextField(blank=True, null=True)
    ate = models.TextField(blank=True, null=True)
    pub_ref = models.TextField(blank=True, null=True)
    rwd_or_rct = models.TextField(blank=True, null=True)
    labe_y_n = models.TextField(blank=True, null=True)
    data_size = models.TextField(blank=True, null=True)
    hte_methods = models.TextField(blank=True, null=True)
    validation = models.TextField(blank=True, null=True)
    markers = models.TextField(blank=True, null=True)
    is_in_guide = models.TextField(blank=True, null=True)
    perspective = models.TextField(blank=True, null=True)
    case_descri = models.TextField(blank=True, null=True)
    risks_descr = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name = "hte"
        verbose_name_plural = "8. hte"
        