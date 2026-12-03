from django.urls import path
from .views import master_cif, master_tab, master_dep, master_loan,customer_data

urlpatterns = [
    # Master CIF
    path("mastercif/", master_cif, name="mastercif"),
    path("mastercif/<int:page>/", master_cif, name="mastercif_paged"),

    # Master Tabungan
    path("mastertab/", master_tab, name="mastertab"),
    path("mastertab/<int:page>/", master_tab, name="mastertab_paged"),

    # Master Deposito
    path("masterdep/", master_dep, name="masterdep"),
    path("masterdep/<int:page>/", master_dep, name="masterdep_paged"),

    # Master Loan
    path("masterloan/", master_loan, name="masterloan"),
    path("masterloan/<int:page>/", master_loan, name="masterloan_paged"),

    # customer
    path("customer/<str:nocif>",customer_data,name="customer_data")
]