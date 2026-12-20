import pandas as pd
from django.core.management.base import BaseCommand
from pharma.models import (
    Compend,
    AtxCatalog,
    MkbCatalog,
    ClinrecContent,
    CongrContent,
    HistoryContent,
    AdvntgsContent,
    HteContent,
)


def clean(val):
    s = str(val).strip()
    return None if s in ("", "nan", "None", "NaN") else s


class Command(BaseCommand):
    help = "Перенос столбик в столбик из Excel без изменений"

    def handle(self, *args, **options):
        file_path = "контент_All_13дек26.xlsx"
        xl = pd.ExcelFile(file_path)

        # Листы идут строго по порядку: 0 - Compend, 1 - ATX, 2 - МКБ, 3 - clinrec, 4 - congr, 5 - history, 6 - advntgs, 7 - hte
        sheets_map = [
            (0, Compend, {}),
            (1, AtxCatalog, {}),
            (2, MkbCatalog, {}),
            (3, ClinrecContent, {}),
            (4, CongrContent, {}),
            (5, HistoryContent, {}),
            (6, AdvntgsContent, {}),
            (7, HteContent, {"atc_code_u.1": "atc_code_u_1"}),
        ]

        for sheet_idx, model_cls, rename_map in sheets_map:
            sheet_name = xl.sheet_names[sheet_idx]
            model_cls.objects.all().delete()
            df = pd.read_excel(xl, sheet_name=sheet_name).iloc[1:]
            if rename_map:
                df = df.rename(columns=rename_map)

            model_fields = {f.name for f in model_cls._meta.fields if f.name != "id"}
            objects = []

            for _, row in df.iterrows():
                data = {}
                has_any_value = False
                for col in df.columns:
                    if col in model_fields:
                        val = clean(row[col])
                        data[col] = val
                        if val is not None:
                            has_any_value = True
                if has_any_value:
                    objects.append(model_cls(**data))

            model_cls.objects.bulk_create(objects, batch_size=1000)
            self.stdout.write(self.style.SUCCESS(f"{sheet_name}: загружено {len(objects)} строк"))
            