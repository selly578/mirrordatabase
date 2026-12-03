from django.forms import ModelForm
from api.models import MasterCIF

class MasterCIFform(ModelForm):
    class Meta:
        model = MasterCIF
        fields = ['nocif','nm','noid','tgllhr','tmplhr','tglbuka','aohand']