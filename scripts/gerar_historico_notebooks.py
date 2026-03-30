"""
Script para gerar histórico de trocas de notebooks.
Rode diretamente no shell do Django:

docker exec -it nttdata_project-web-1 python manage.py shell < gerar_historico_notebooks.py
"""

from datetime import date
from apps.notebooks.models import Notebook, NotebookHistorico
from apps.colaboradores.models import Colaborador

# Limpa histórico existente para recriar limpo
NotebookHistorico.objects.all().delete()
print("Histórico anterior apagado.")

def colab(username):
    try:
        return Colaborador.objects.get(username=username)
    except Colaborador.DoesNotExist:
        return None

def notebook(serie):
    try:
        return Notebook.objects.get(numero_serie=serie)
    except Notebook.DoesNotExist:
        return None

# Histórico de trocas por notebook
# (serie, responsavel_username, dt_inicio, dt_fim, observacao)
historicos = [

    # SN-NTT-0001 — passou por 3 responsáveis
    ("SN-NTT-0001", "lucas.mendes",    date(2023, 1, 10), date(2023, 8, 15),  "Notebook novo — alocado ao Lucas"),
    ("SN-NTT-0001", "pedro.silva",     date(2023, 8, 16), date(2024, 3, 20),  "Transferido para Pedro após saída do projeto"),
    ("SN-NTT-0001", "admin",           date(2024, 3, 21), None,               "Em uso pelo administrador"),

    # SN-NTT-0002 — ana.ferreira desde o início
    ("SN-NTT-0002", "ana.ferreira",    date(2022, 6, 1),  date(2023, 6, 1),   "Primeiro uso — projeto Itaú"),
    ("SN-NTT-0002", "mariana.costa",   date(2023, 6, 2),  date(2024, 1, 31),  "Transferido para Mariana"),
    ("SN-NTT-0002", "ana.ferreira",    date(2024, 2, 1),  None,               "Retornou para Ana Paula"),

    # SN-NTT-0003 — beatriz
    ("SN-NTT-0003", "fernanda.souza",  date(2023, 3, 1),  date(2023, 11, 30), "Uso em projeto Petrobras"),
    ("SN-NTT-0003", "beatriz.oliveira",date(2023, 12, 1), None,               "Alocado para Beatriz — projeto Bradesco"),

    # SN-NTT-0004 — camila
    ("SN-NTT-0004", "thiago.barbosa",  date(2022, 9, 1),  date(2023, 5, 15),  "DevOps Thiago — projeto Vale"),
    ("SN-NTT-0004", "gabriel.nasc",    date(2023, 5, 16), date(2024, 2, 28),  "Transferido para Gabriel"),
    ("SN-NTT-0004", "camila.torres",   date(2024, 3, 1),  None,               "Em uso por Camila — análise de dados"),

    # SN-NTT-0005 — carlos
    ("SN-NTT-0005", "roberto.alves",   date(2022, 1, 1),  date(2022, 12, 31), "Uso inicial — Roberto Tech Lead"),
    ("SN-NTT-0005", "larissa.freitas", date(2023, 1, 1),  date(2023, 9, 30),  "Scrum Master Larissa"),
    ("SN-NTT-0005", "carlos.lima",     date(2023, 10, 1), None,               "Diretor Carlos Lima"),

    # SN-NTT-0006 — gabriel
    ("SN-NTT-0006", "diego.carvalho",  date(2024, 1, 1),  date(2024, 7, 31),  "Frontend Diego — projeto Magalu"),
    ("SN-NTT-0006", "gabriel.nasc",    date(2024, 8, 1),  None,               "Backend Gabriel — projeto Itaú"),

    # SN-NTT-0007 — inativo, último responsável saiu
    ("SN-NTT-0007", "lucas.mendes",    date(2023, 2, 1),  date(2023, 7, 31),  "Em uso por Lucas"),
    ("SN-NTT-0007", "pedro.silva",     date(2023, 8, 1),  date(2024, 6, 30),  "Transferido para Pedro"),
    # Sem responsável atual — notebook inativo

    # SN-CLI-0001 — cliente Itaú, Diego responsável
    ("SN-CLI-0001", "mariana.costa",   date(2023, 6, 1),  date(2024, 1, 31),  "Patrimônio cliente — Mariana no Itaú"),
    ("SN-CLI-0001", "diego.carvalho",  date(2024, 2, 1),  None,               "Diego assumiu responsabilidade"),

    # SN-CLI-0002 — cliente Bradesco, Fernanda
    ("SN-CLI-0002", "camila.torres",   date(2023, 9, 1),  date(2024, 5, 31),  "Camila — análise Bradesco"),
    ("SN-CLI-0002", "fernanda.souza",  date(2024, 6, 1),  None,               "Fernanda assumiu"),

    # SN-CLI-0003 — cliente Petrobras, Fábio
    ("SN-CLI-0003", "roberto.alves",   date(2023, 1, 15), date(2023, 12, 31), "Roberto — arquitetura Petrobras"),
    ("SN-CLI-0003", "fabio",           date(2024, 1, 1),  None,               "Fábio assumiu responsabilidade"),
]

criados = 0
for serie, username, dt_inicio, dt_fim, obs in historicos:
    nb   = notebook(serie)
    resp = colab(username)

    if not nb:
        print(f"  ⚠ Notebook não encontrado: {serie}")
        continue
    if not resp:
        print(f"  ⚠ Colaborador não encontrado: {username}")
        continue

    NotebookHistorico.objects.create(
        notebook=nb,
        responsavel=resp,
        dt_inicio=dt_inicio,
        dt_fim=dt_fim,
        observacao=obs,
    )
    criados += 1

print(f"\n✅ {criados} registros de histórico criados.")
print(f"Total no banco: {NotebookHistorico.objects.count()}")

# Exibe resumo por notebook
print("\nResumo:")
for nb in Notebook.objects.all().order_by("numero_serie"):
    total = NotebookHistorico.objects.filter(notebook=nb).count()
    atual = NotebookHistorico.objects.filter(notebook=nb, dt_fim__isnull=True).first()
    resp_atual = atual.responsavel.nome if atual and atual.responsavel else "—"
    print(f"  {nb.numero_serie}: {total} registros | atual: {resp_atual}")