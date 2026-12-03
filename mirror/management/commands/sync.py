from django.db import transaction, IntegrityError
from django.core.management.base import BaseCommand, CommandError
from datetime import datetime
import time
from itertools import islice

from ...models import Mcif,Tofdep,Toflmb,Toftabb,Toftabeom,Tofdepeom,Toflmbeom
from api.models import MasterCIF,MasterDep,MasterLoan,MasterTab,MasterTabEOM,MasterDepEOM,MasterLoanEOM

class Command(BaseCommand):
    help = "Sync to backup database"
    def parse_date(self,value):
        if value is None:
            return None
        if value == "":
            return None
        if value == "“”":
            return None
        value = str(value).strip()
        if value  in ("0", "00000000"):
                return None
        try:
            return datetime.strptime(
                str(value).strip(),
                "%Y%m%d"
            ).date()

        except ValueError:
            self.stdout.write(self.style.WARNING(f"WARNING: tanggal tidak valid: {value!r}"))
            return None
    def sync(
        self,
        source_model,
        target_model,
        primary_key_field: str,
        fields_mapping: dict,
        size: int = 2000,
        convert_date: list[str] | None = None,
    ):
        convert_date = convert_date or []

        fields_to_fetch = list(fields_mapping.keys())

        source_data = (
            source_model.objects.using("backup")
            .values(*fields_to_fetch)
            .iterator(chunk_size=size)
        )

        target_fields = list(fields_mapping.values())
        update_fields = [
            field for field in target_fields
            if field != primary_key_field
        ]

        total = 0

        while True:
            batch_rows = list(islice(source_data, size))

            if not batch_rows:
                break

            keys = [row[primary_key_field] for row in batch_rows]

            existing = {
                getattr(obj, primary_key_field): obj
                for obj in target_model.objects.filter(
                    **{
                        f"{primary_key_field}__in": keys
                    }
                )
            }

            to_create = []
            to_update = []

            for row in batch_rows:
                model_kwargs = {}

                for source_field, target_field in fields_mapping.items():
                    val = row[source_field]

                    if target_field in convert_date:
                        val = self.parse_date(val)

                    model_kwargs[target_field] = val

                key = model_kwargs[primary_key_field]
                obj = existing.get(key)
                # with transaction.atomic():
                if obj is None:
                    to_create.append(target_model(**model_kwargs))
                else:
                    for field in update_fields:
                        setattr(obj, field, model_kwargs[field])
                    to_update.append(obj)
            with transaction.atomic():
                if to_update:
                    target_model.objects.bulk_update(
                        to_update,
                        update_fields,
                        batch_size=500,
                    )

                if to_create:
                    target_model.objects.bulk_create(
                        to_create,
                        batch_size=500,
                    )

                total += len(batch_rows)

                self.stdout.write(
                    self.style.SUCCESS(
                        f"{target_model.__name__}: {total:,} baris diproses"
                    )
                )

    def handle(self, *args, **options):
        try:
            
            start_time = time.perf_counter()
            master_cif_fields = {
                        'nocif': 'nocif', 'nm': 'nm', 'alamat': 'alamat', 'sex': 'sex',
                        'golcust': 'golcust', 'nmkecil': 'nmkecil', 'noid': 'noid',
                        'tgllhr': 'tgllhr', 'tmplhr': 'tmplhr', 'hp': 'hp',
                        'tglbuka': 'tglbuka', 'aohand': 'aohand'
            }
            self.sync(Mcif,MasterCIF,'nocif',master_cif_fields,convert_date=['tgllhr','tglbuka'])
            master_tab_fields = {
                "notab": "notab",
                "nocif": "nocif",
                "snama": "snama",
                "fnama": "fnama",
                "tglbuka": "tglbuka",
                "tgltutup": "tgltutup",
                "sahirrp": "sahirrp",
                "kodeaoh": "kodeaoh",
                "kodeprd": "kodeprd",
            }

            self.sync(
                Toftabb,
                MasterTab,
                "notab",
                master_tab_fields,
                convert_date=["tglbuka", "tgltutup"],
            )
            master_dep_fields = {
                "nodep": "nodep",
                "nocif": "nocif",
                "nobilyet": "nobilyet",
                "nama": "nama",
                "kdprd": "kdprd",
                "nomrp": "nomrp",
                "jkwaktu": "jkwaktu",
                "tglbuka": "tglbuka",
                "tgljtempo": "tgljtempo",
                "aro": "aro",
                "nisbah": "nisbah",
                "spread": "spread",
                "kodeaoh": "kodeaoh"
            }

            self.sync(
                Tofdep,
                MasterDep,
                "nodep",
                master_dep_fields,
                convert_date=["tglbuka", "tgljtempo"],
            )
            master_loan_fields = {
                "nokontrak": "nokontrak",
                "nocif": "nocif",
                "terkait": "terkait",
                "nama": "nama",
                "kdprd": "kdprd",
                "mdlawal": "mdlawal",
                "mgnawal": "mgnawal",
                "osmdlold": "osmdlold",
                "osmgnold": "osmgnold",
                "mtsmdl": "mtsmdl",
                "mtsmgn": "mtsmgn",
                "osmdlc": "osmdlc",
                "osmgnc": "osmgnc",
                "osmdlcv": "osmdlcv",
                "osmgncv": "osmgncv",
                "osmdlref": "osmdlref",
                "osmdlaset": "osmdlaset",
                "tglakadn": "tglakadn",
                "jw": "jw",
                "kdjw": "kdjw",
                "tgleff": "tgleff",
                "tglexp": "tglexp",
            }

            self.sync(
                Toflmb,
                MasterLoan,
                "nokontrak",
                master_loan_fields,
                convert_date=["tglakadn", "tgleff", "tglexp"],
            )
            
            master_tab_eom_fields = {
                "notab": "notab",
                "nocif": "nocif",
                "sahirrp": "sahirrp",
                "kdprd": "kdprd",
                "periode": "periode",
            }

            # self.sync(
            #     Toftabeom,
            #     MasterTabEOM,
            #     "notab",
            #     master_tab_eom_fields,
            #     convert_date=[],
            # )


            master_dep_eom_fields = {
                "nodep": "nodep",
                "nocif": "nocif",
                "nobilyet": "nobilyet",
                "nama": "nama",
                "kdprd": "kdprd",
                "nomrp": "nomrp",
                "jkwaktu": "jkwaktu",
                "tglbuka": "tglbuka",
                "tgljtempo": "tgljtempo",
                "nisbah": "nisbah",
                "spread": "spread",
                "periode": "periode",
            }

            # self.sync(
            #     Tofdepeom,
            #     MasterDepEOM,
            #     "nodep",
            #     master_dep_eom_fields,
            #     convert_date=["tglbuka", "tgljtempo"],
            # )

            master_loan_eom_fields = {
                "nokontrak": "nokontrak",
                "nocif": "nocif",
                "nama": "nama",
                "kdprd": "kdprd",
                "mdlawal": "mdlawal",
                "mgnawal": "mgnawal",
                "mtsmdl": "mtsmdl",
                "mtsmgn": "mtsmgn",
                "osmdlc": "osmdlc",
                "osmgnc": "osmgnc",
                "tglakadn": "tglakadn",
                "jw": "jw",
                "kdjw": "kdjw",
                "tgleff": "tgleff",
                "tglexp": "tglexp",
                "periode": "periode",
            }

            # self.sync(
            #     Toflmbeom,
            #     MasterLoanEOM,
            #     "nokontrak",
            #     master_loan_eom_fields,
            #     convert_date=["tglakadn", "tgleff", "tglexp"],
            # )
            end_time = time.perf_counter()
            execution_time = end_time - start_time
            self.stdout.write(self.style.SUCCESS(f"Sucesfully inserted to database in {execution_time:.2f}s"))                        


        except IntegrityError:
            raise CommandError
        except AssertionError as e:
            self.stdout.write(self.style.WARNING(e))
        else:
            self.stdout.write(self.style.SUCCESS("Successfully sync database!"))
        