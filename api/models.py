from django.db import models


class MasterCIF(models.Model):
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nm = models.CharField(max_length=250, null=True, blank=True)
    alamat = models.CharField(max_length=250, null=True, blank=True)
    sex = models.CharField(max_length=50, null=True, blank=True)
    golcust = models.CharField(max_length=50, null=True, blank=True)
    nmkecil = models.CharField(max_length=250, null=True, blank=True)
    noid = models.CharField(max_length=100, null=True, blank=True)
    tgllhr = models.DateField(null=True, blank=True)
    tmplhr = models.CharField(max_length=250, null=True, blank=True)
    hp = models.CharField(max_length=50, null=True, blank=True)
    tglbuka = models.DateField(null=True, blank=True)
    aohand = models.CharField(max_length=100, null=True, blank=True)
    nasabah_OJK = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = True
        ordering = ['nocif','tglbuka']


class MasterTab(models.Model):
    notab = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False
    )
    snama = models.CharField(max_length=250, null=True, blank=True)
    fnama = models.CharField(max_length=250, null=True, blank=True)
    tglbuka = models.DateField(null=True, blank=True)
    tgltutup = models.DateField(null=True, blank=True)
    sahirrp = models.CharField(max_length=250, null=True, blank=True)
    kodeaoh = models.CharField(max_length=250, null=True, blank=True)
    kodeprd = models.CharField(max_length=250, null=True, blank=True)

    class Meta:
        managed = True


class MasterDep(models.Model):
    nodep = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False
    )
    nobilyet = models.CharField(max_length=250, null=True, blank=True)
    nama = models.CharField(max_length=250, null=True, blank=True)
    kdprd = models.CharField(max_length=250, null=True, blank=True)
    nomrp = models.CharField(max_length=250, null=True, blank=True)
    jkwaktu = models.CharField(max_length=250, null=True, blank=True)
    tglbuka =models.DateField(null=True, blank=True)
    tgljtempo = models.DateField(null=True, blank=True)
    aro = models.CharField(max_length=250, null=True, blank=True)
    nisbah = models.CharField(max_length=250, null=True, blank=True)
    spread = models.CharField(max_length=250, null=True, blank=True)
    kodeaoh = models.CharField(max_length=250, null=True, blank=True)
    class Meta:
        managed = True


class MasterLoan(models.Model):
    nokontrak = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False
    )
    terkait = models.CharField(max_length=250, null=True, blank=True)
    nama = models.CharField(max_length=250, null=True, blank=True)
    kdprd = models.CharField(max_length=250, null=True, blank=True)
    mdlawal = models.CharField(max_length=250, null=True, blank=True)
    mgnawal = models.CharField(max_length=250, null=True, blank=True)
    osmdlold = models.CharField(max_length=250, null=True, blank=True)
    osmgnold = models.CharField(max_length=250, null=True, blank=True)
    mtsmdl = models.CharField(max_length=250, null=True, blank=True)
    mtsmgn = models.CharField(max_length=250, null=True, blank=True)
    osmdlc = models.CharField(max_length=250, null=True, blank=True)
    osmgnc = models.CharField(max_length=250, null=True, blank=True)
    osmdlcv = models.CharField(max_length=250, null=True, blank=True)
    osmgncv = models.CharField(max_length=250, null=True, blank=True)
    osmdlref = models.CharField(max_length=250, null=True, blank=True)
    osmdlaset = models.CharField(max_length=250, null=True, blank=True)
    tglakadn = models.DateField(null=True, blank=True)
    jw = models.CharField(max_length=250, null=True, blank=True)
    kdjw = models.CharField(max_length=250, null=True, blank=True)
    tgleff = models.DateField(null=True, blank=True)
    tglexp = models.DateField(null=True, blank=True)

    class Meta:
        managed = True

class MasterTabEOM(models.Model):
    notab = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False
    )

    sahirrp = models.CharField(max_length=250, null=True, blank=True)
    kdprd = models.CharField(max_length=250, null=True, blank=True)
    periode = models.CharField(max_length=6)

    class Meta:
        managed = True

class MasterDepEOM(models.Model):
    nodep = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False
    )
    nobilyet = models.CharField(max_length=250, null=True, blank=True)
    nama = models.CharField(max_length=250, null=True, blank=True)
    kdprd = models.CharField(max_length=250, null=True, blank=True)
    nomrp = models.CharField(max_length=250, null=True, blank=True)
    jkwaktu = models.CharField(max_length=250, null=True, blank=True)
    tglbuka =models.DateField(null=True, blank=True)
    tgljtempo = models.DateField(null=True, blank=True)
    nisbah = models.CharField(max_length=250, null=True, blank=True)
    spread = models.CharField(max_length=250, null=True, blank=True)
    periode = models.CharField(max_length=6)

    class Meta:
        managed = True

class MasterLoanEOM(models.Model):
    nokontrak = models.CharField(
        max_length=250,
        null=False,
        blank=False,
        primary_key=True
    )
    nocif = models.CharField(
        max_length=250,
        null=False,
        blank=False
    )
    
    nama = models.CharField(max_length=250, null=True, blank=True)
    kdprd = models.CharField(max_length=250, null=True, blank=True)
    mdlawal = models.CharField(max_length=250, null=True, blank=True)
    mgnawal = models.CharField(max_length=250, null=True, blank=True)
    mtsmdl = models.CharField(max_length=250, null=True, blank=True)
    mtsmgn = models.CharField(max_length=250, null=True, blank=True)
    osmdlc = models.CharField(max_length=250, null=True, blank=True)
    osmgnc = models.CharField(max_length=250, null=True, blank=True)
    tglakadn = models.DateField(null=True, blank=True)
    jw = models.CharField(max_length=250, null=True, blank=True)
    kdjw = models.CharField(max_length=250, null=True, blank=True)
    tgleff = models.DateField(null=True, blank=True)
    tglexp = models.DateField(null=True, blank=True)
    periode = models.CharField(max_length=6)

    class Meta:
        managed = True

class AccountOfficer(models.Model):
    nama = models.CharField(max_length=250, null=True, blank=True)
    kode = models.CharField(max_length=250, null=True, blank=True)
    manager = models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True)

    def __str__(self):
        return self.nama