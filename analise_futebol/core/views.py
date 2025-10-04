from django.shortcuts import render
from .services import carregar_dados
import datetime

def home(request):
    hoje = datetime.date.today()
    df_historicos, df_futuros, data_br, data_iso = carregar_dados(hoje)

    return render(request, "core/home.html", {
        "data": data_br,
        "historicos": df_historicos.head(10).to_html(classes="table table-striped"),
        "futuros": df_futuros.head(10).to_html(classes="table table-striped")
    })
