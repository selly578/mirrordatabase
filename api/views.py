from django.http import HttpRequest, HttpResponse,JsonResponse
from django.core.paginator import Paginator
from django.core.serializers import serialize

from .models import MasterCIF, MasterDep, MasterTab, MasterLoan
from .filters import filter_query


def master_cif(request: HttpRequest, page: int = 1):
    FILTERS = {
        "nocif": "exact",
        "nm": "icontains",
        "tglbuka_from": "gte",
        "tglbuka_to": "lte",
        "tglbuka": "exact",
        "aohand": "exact",
       
    }

    queryset = filter_query(FILTERS, MasterCIF, request.GET)
    paginator = Paginator(queryset, 100)
    page_obj = paginator.get_page(page)

    return HttpResponse(
        serialize("json", page_obj.object_list),
        content_type="application/json",
    )


def master_tab(request: HttpRequest, page: int = 1):
    FILTERS = {
        "notab": "exact",
        "nocif": "exact",
        "snama": "icontains",
        "tglbuka_from": "gte",
        "tglbuka_to": "lte",
        "tglbuka": "exact",
        "kodeaoh": "exact",
        "kodeprd": "exact",
    }

    queryset = filter_query(FILTERS, MasterTab, request.GET)
    paginator = Paginator(queryset, 100)
    page_obj = paginator.get_page(page)

    return HttpResponse(
        serialize("json", page_obj.object_list),
        content_type="application/json",
    )


def master_dep(request: HttpRequest, page: int = 1):
    FILTERS = {
        "nodep": "exact",
        "nocif": "exact",
        "nama": "icontains",
        "tglbuka_from": "gte",
        "tglbuka_to": "lte",
        "tglbuka": "exact",
        "kodeaoh": "exact",
        "kdprd": "exact",
    }

    queryset = filter_query(FILTERS, MasterDep, request.GET)
    paginator = Paginator(queryset, 100)
    page_obj = paginator.get_page(page)

    return HttpResponse(
        serialize("json", page_obj.object_list),
        content_type="application/json",
    )


def master_loan(request: HttpRequest, page: int = 1):
    FILTERS = {
        "nokontrak": "exact",
        "nocif": "exact",
        "nama": "icontains",
        "tglakadn_from": "gte",
        "tglakadn_to": "lte",
        "tglakadn": "exact",
    }

    queryset = filter_query(FILTERS, MasterLoan, request.GET)
    paginator = Paginator(queryset, 100)
    page_obj = paginator.get_page(page)

    return HttpResponse(
        serialize("json", page_obj.object_list),
        content_type="application/json",
    )

def customer_data(request: HttpRequest,nocif: str):
    cif = MasterCIF.objects.filter(nocif=nocif).first()
    tab = MasterTab.objects.filter(nocif=nocif)
    dep = MasterTab.objects.filter(nocif=nocif)
    loan = MasterLoan.objects.filter(nocif=nocif)

    data = {
        "cif": {
            "nocif": cif.nocif,
            "nm": cif.nm,
            "noid": cif.noid,
            "alamat": cif.alamat,
            "tgllhr": cif.tgllhr.isoformat() if cif.tgllhr else None,
        },
        "tabungan": list(tab.values()),
        "deposito": list(dep.values()),
        "pembiayaan": list(loan.values()),
    }

    return JsonResponse({
        "cif": {
            "nocif": cif.nocif,
            "nm": cif.nm,
            "noid": cif.noid,
            "alamat": cif.alamat,
            "tgllhr": cif.tgllhr.isoformat() if cif.tgllhr else None,
        },
        "tabungan": list(tab.values()),
        "deposito": list(dep.values()),
        "pembiayaan": list(loan.values()),
    })