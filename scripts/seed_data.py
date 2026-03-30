"""
seed_data.py — População completa do sistema NTT Data Gestão
=============================================================
Cria todos os dados do sistema do zero, incluindo o usuário Ricardo.

Uso:
    docker exec -it nttdata_project-web-1 python manage.py shell < frontend/scripts/seed_data.py

ATENÇÃO: Este script é idempotente — pode ser rodado múltiplas vezes
         sem duplicar dados (usa get_or_create em todo lugar).
"""

import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

from datetime import date, timedelta
from django.contrib.auth.hashers import make_password
from django.utils import timezone

print("=" * 60)
print("🚀 NTT Data Gestão — Seed Data")
print("=" * 60)


# ─────────────────────────────────────────────────────────────
# 1. COLABORADORES
# ─────────────────────────────────────────────────────────────
print("\n[1/8] Criando colaboradores...")

from apps.colaboradores.models import Colaborador

colaboradores_data = [
    # (username, nome, email, cargo, funcao, role, cidade, estado, matricula, password, is_superuser, is_staff)
    ("ricardo",        "Ricardo Gabriel",       "ricardo.gabriel@global.ntt",      "Gestor Global",         "Gestor",           "gestor",           "São Paulo",       "SP", "NTT0000", "ricardo@2026",   True,  True),
    ("carlos.lima",    "Carlos Eduardo Lima",   "carlos.lima@nttdata.com",         "Diretor de Tecnologia", "Diretor",          "diretor",          "São Paulo",       "SP", "NTT0001", "NTTData@2024",   False, False),
    ("ana.ferreira",   "Ana Paula Ferreira",    "ana.ferreira@nttdata.com",        "Gerente de Projetos",   "Gerente",          "gestor",           "São Paulo",       "SP", "NTT0002", "NTTData@2024",   False, False),
    ("juliana.ramos",  "Juliana Ramos",         "juliana.ramos@nttdata.com",       "Gerente de Contas",     "Gerente",          "gestor",           "São Paulo",       "SP", "NTT0003", "NTTData@2024",   False, False),
    ("patricia.gomes", "Patrícia Gomes",        "patricia.gomes@nttdata.com",      "Gerente Sênior",        "Gestora",          "gestor",           "São Paulo",       "SP", "NTT0004", "NTTData@2024",   False, False),
    ("roberto.alves",  "Roberto Alves",         "roberto.alves@nttdata.com",       "Tech Lead",             "Arquiteto",        "gerente_projeto",  "Rio de Janeiro",  "RJ", "NTT0005", "NTTData@2024",   False, False),
    ("larissa.freitas","Larissa Freitas",        "larissa.freitas@nttdata.com",     "Coordenadora",          "Scrum Master",     "gerente_projeto",  "Brasília",        "DF", "NTT0006", "NTTData@2024",   False, False),
    ("mariana.costa",  "Mariana Costa",         "mariana.costa@nttdata.com",       "Analista Sênior",       "Desenvolvedora",   "operador",         "Campinas",        "SP", "NTT0007", "NTTData@2024",   False, False),
    ("fernanda.souza", "Fernanda Souza",        "fernanda.souza@nttdata.com",      "Analista Pleno",        "Desenvolvedora",   "operador",         "Belo Horizonte",  "MG", "NTT0008", "NTTData@2024",   False, False),
    ("lucas.mendes",   "Lucas Mendes",          "lucas.mendes@nttdata.com",        "Analista Júnior",       "Desenvolvedor",    "operador",         "Porto Alegre",    "RS", "NTT0009", "NTTData@2024",   False, False),
    ("pedro.silva",    "Pedro Henrique Silva",  "pedro.silva@nttdata.com",         "Analista Sênior",       "QA Engineer",      "operador",         "Curitiba",        "PR", "NTT0010", "NTTData@2024",   False, False),
    ("camila.torres",  "Camila Torres",         "camila.torres@nttdata.com",       "Analista Pleno",        "Data Analyst",     "operador",         "São Paulo",       "SP", "NTT0011", "NTTData@2024",   False, False),
    ("thiago.barbosa", "Thiago Barbosa",        "thiago.barbosa@nttdata.com",      "Especialista",          "DevOps",           "operador",         "Recife",          "PE", "NTT0012", "NTTData@2024",   False, False),
    ("beatriz.oliveira","Beatriz Oliveira",     "beatriz.oliveira@nttdata.com",    "Analista Júnior",       "Desenvolvedora",   "operador",         "Fortaleza",       "CE", "NTT0013", "NTTData@2024",   False, False),
    ("gabriel.nasc",   "Gabriel Nascimento",    "gabriel.nasc@nttdata.com",        "Analista Sênior",       "Backend Dev",      "operador",         "São Paulo",       "SP", "NTT0014", "NTTData@2024",   False, False),
    ("diego.carvalho", "Diego Carvalho",        "diego.carvalho@nttdata.com",      "Analista Pleno",        "Frontend Dev",     "operador",         "Salvador",        "BA", "NTT0015", "NTTData@2024",   False, False),
]

colabs = {}
for (username, nome, email, cargo, funcao, role, cidade, estado,
     matricula, senha, is_su, is_staff) in colaboradores_data:
    obj, created = Colaborador.objects.get_or_create(
        username=username,
        defaults={
            "nome": nome,
            "email": email,
            "cargo": cargo,
            "funcao": funcao,
            "role": role,
            "cidade": cidade,
            "estado": estado,
            "matricula": matricula,
            "password": make_password(senha),
            "is_active": True,
            "is_superuser": is_su,
            "is_staff": is_staff,
            "status": "ativo",
            "dt_admissao": date(2020, 1, 1) + timedelta(days=hash(username) % 1000),
        }
    )
    if is_su:
        obj.is_superuser = True
        obj.is_staff = True
        obj.role = role
        obj.save()
    colabs[username] = obj

# Hierarquia
diretor  = colabs["carlos.lima"]
g1       = colabs["ana.ferreira"]
g2       = colabs["juliana.ramos"]
g3       = colabs["patricia.gomes"]
ricardo  = colabs["ricardo"]

for g in [g1, g2, g3]:
    g.gestor_direto = diretor; g.save()

ricardo.gestor_direto = diretor; ricardo.save()

for u in ["mariana.costa","roberto.alves","fernanda.souza","lucas.mendes","pedro.silva"]:
    c = colabs[u]; c.gestor_direto = g1; c.save()
for u in ["camila.torres","thiago.barbosa","beatriz.oliveira"]:
    c = colabs[u]; c.gestor_direto = g2; c.save()
for u in ["gabriel.nasc","larissa.freitas","diego.carvalho"]:
    c = colabs[u]; c.gestor_direto = g3; c.save()

print(f"   ✓ {Colaborador.objects.count()} colaboradores")


# ─────────────────────────────────────────────────────────────
# 2. CLIENTES
# ─────────────────────────────────────────────────────────────
print("\n[2/8] Criando clientes...")

from apps.clientes.models import Cliente

clientes_data = [
    ("60.701.190/0001-04", "Banco Itaú S.A.",        g1),
    ("60.746.948/0001-12", "Bradesco S.A.",           g1),
    ("33.000.167/0001-01", "Petrobras S.A.",          g2),
    ("33.592.510/0001-54", "Vale S.A.",               g2),
    ("07.689.002/0001-89", "Embraer S.A.",            g3),
    ("47.960.950/0001-21", "Magazine Luiza S.A.",     g3),
    ("00.000.000/0001-91", "Banco do Brasil S.A.",    g1),
    ("33.166.954/0001-73", "Eletrobras S.A.",         g2),
]

clts = {}
for cnpj, nome, resp in clientes_data:
    obj, _ = Cliente.objects.get_or_create(
        cnpj=cnpj,
        defaults={"nome": nome, "resp_nttdata": resp}
    )
    clts[nome] = obj

print(f"   ✓ {Cliente.objects.count()} clientes")


# ─────────────────────────────────────────────────────────────
# 3. CENTROS DE CUSTO
# ─────────────────────────────────────────────────────────────
print("\n[3/8] Criando centros de custo...")

from apps.centrocusto.models import CentroCusto

cc_data = [
    ("CC-ITU-001", "Itaú — Core Banking",            "Banco Itaú S.A."),
    ("CC-ITU-002", "Itaú — Digital Transformation",  "Banco Itaú S.A."),
    ("CC-BRD-001", "Bradesco — Open Finance",         "Bradesco S.A."),
    ("CC-BRD-002", "Bradesco — Data Platform",        "Bradesco S.A."),
    ("CC-PTB-001", "Petrobras — E&P Systems",         "Petrobras S.A."),
    ("CC-PTB-002", "Petrobras — Digital Upstream",    "Petrobras S.A."),
    ("CC-VLE-001", "Vale — Mining Intelligence",      "Vale S.A."),
    ("CC-EMB-001", "Embraer — Avionics Software",     "Embraer S.A."),
    ("CC-MGL-001", "Magalu — E-Commerce Platform",   "Magazine Luiza S.A."),
    ("CC-BB-001",  "Banco do Brasil — Open Banking",  "Banco do Brasil S.A."),
    ("CC-ELT-001", "Eletrobras — Smart Grid",         "Eletrobras S.A."),
    ("CC-INT-001", "Interno — P&D NTT Data",          None),
    ("CC-INT-002", "Interno — Infraestrutura",        None),
]

ccs = {}
for codigo, descricao, cliente_nome in cc_data:
    cliente = clts.get(cliente_nome) if cliente_nome else None
    obj, _ = CentroCusto.objects.get_or_create(
        codigo=codigo,
        defaults={"descricao": descricao, "cliente": cliente, "ativo": True}
    )
    ccs[codigo] = obj

print(f"   ✓ {CentroCusto.objects.count()} centros de custo")


# ─────────────────────────────────────────────────────────────
# 4. CONTRATOS
# ─────────────────────────────────────────────────────────────
print("\n[4/8] Criando contratos...")

from apps.contratos.models import Contrato

hoje = timezone.now().date()

contratos_data = [
    # (codigo, cliente_nome, fte, dt_inicio, dt_fim, renova, ov_ant, pre_vendas, ger_conta)
    ("CTR-2024-001", "Banco Itaú S.A.",       50, date(2024,1,1),  date(2025,12,31), True,  "OV-2023-001", "Comercial NTT",  "Ana Paula Ferreira"),
    ("CTR-2024-002", "Banco Itaú S.A.",       30, date(2024,6,1),  date(2026,5,31),  True,  "OV-2024-001", "Comercial NTT",  "Ana Paula Ferreira"),
    ("CTR-2024-003", "Bradesco S.A.",          40, date(2024,3,1),  date(2025,2,28),  False, "OV-2023-002", "Comercial NTT",  "Juliana Ramos"),
    ("CTR-2024-004", "Bradesco S.A.",          20, date(2024,9,1),  date(2026,8,31),  True,  "OV-2024-002", "Comercial NTT",  "Juliana Ramos"),
    ("CTR-2023-001", "Petrobras S.A.",         60, date(2023,1,1),  date(2025,12,31), True,  "OV-2022-001", "Comercial NTT",  "Patrícia Gomes"),
    ("CTR-2024-005", "Vale S.A.",              35, date(2024,4,1),  date(2026,3,31),  True,  "OV-2023-003", "Comercial NTT",  "Patrícia Gomes"),
    ("CTR-2024-006", "Embraer S.A.",           25, date(2024,7,1),  date(2025,6,30),  False, "OV-2023-004", "Comercial NTT",  "Ana Paula Ferreira"),
    ("CTR-2025-001", "Magazine Luiza S.A.",    45, date(2025,1,1),  date(2026,12,31), True,  "OV-2024-003", "Comercial NTT",  "Juliana Ramos"),
    ("CTR-2025-002", "Banco do Brasil S.A.",   30, date(2025,3,1),  hoje+timedelta(days=20), True, "OV-2024-004", "Comercial NTT", "Ana Paula Ferreira"),
    ("CTR-2024-007", "Eletrobras S.A.",        20, date(2024,5,1),  date(2025,4,30),  False, "OV-2023-005", "Comercial NTT",  "Patrícia Gomes"),
]

ctrs = {}
for (codigo, cliente_nome, fte, dt_i, dt_f, renova, ov_ant, pre_v, ger_c) in contratos_data:
    obj, _ = Contrato.objects.get_or_create(
        codigo=codigo,
        defaults={
            "cliente": clts[cliente_nome],
            "fte": fte,
            "dt_inicio": dt_i,
            "dt_fim": dt_f,
            "renova": renova,
            "ov_anterior": ov_ant,
            "contato_pre_vendas": pre_v,
            "gerente_conta": ger_c,
        }
    )
    ctrs[codigo] = obj

print(f"   ✓ {Contrato.objects.count()} contratos")


# ─────────────────────────────────────────────────────────────
# 5. PROJETOS
# ─────────────────────────────────────────────────────────────
print("\n[5/8] Criando projetos...")

from apps.projetos.models import Projeto

projetos_data = [
    # (nome, cliente, contrato, cc, prev, atual, ov, gestor, dt_ini, dt_fim, ativo, pend)
    ("Banco Itaú — Core Banking",           "Banco Itaú S.A.",      "CTR-2024-001", "CC-ITU-001", 8,  6, "OV-P001", "ana.ferreira",   date(2024,1,15),  date(2025,12,31), True,  False),
    ("Banco Itaú — Digital Transformation", "Banco Itaú S.A.",      "CTR-2024-002", "CC-ITU-002", 5,  4, "OV-P002", "ana.ferreira",   date(2024,6,1),   date(2026,5,31),  True,  False),
    ("Bradesco — Open Finance",             "Bradesco S.A.",         "CTR-2024-003", "CC-BRD-001", 6,  3, "OV-P003", "juliana.ramos",  date(2024,3,1),   date(2025,2,28),  True,  False),
    ("Bradesco — Data Platform",            "Bradesco S.A.",         "CTR-2024-004", "CC-BRD-002", 4,  4, "OV-P004", "juliana.ramos",  date(2024,9,1),   date(2026,8,31),  True,  False),
    ("Petrobras — E&P Systems",             "Petrobras S.A.",        "CTR-2023-001", "CC-PTB-001", 10, 7, "OV-P005", "patricia.gomes", date(2023,1,1),   date(2025,12,31), True,  False),
    ("Petrobras — Digital Upstream",        "Petrobras S.A.",        "CTR-2023-001", "CC-PTB-002", 5,  2, "OV-P006", "patricia.gomes", date(2024,6,1),   date(2025,12,31), True,  True),
    ("Vale — Mining Intelligence",          "Vale S.A.",             "CTR-2024-005", "CC-VLE-001", 6,  5, "OV-P007", "patricia.gomes", date(2024,4,1),   date(2026,3,31),  True,  False),
    ("Embraer — Avionics Software",         "Embraer S.A.",          "CTR-2024-006", "CC-EMB-001", 4,  2, "OV-P008", "ana.ferreira",   date(2024,7,1),   date(2025,6,30),  True,  False),
    ("Magazine Luiza — E-Commerce Platform","Magazine Luiza S.A.",   "CTR-2025-001", "CC-MGL-001", 8,  6, "OV-P009", "juliana.ramos",  date(2025,1,1),   date(2026,12,31), True,  False),
    ("Banco do Brasil — Open Banking",      "Banco do Brasil S.A.",  "CTR-2025-002", "CC-BB-001",  6,  0, "OV-P010", "ana.ferreira",   date(2025,3,1),   date(2026,3,31),  True,  True),
    ("Eletrobras — Smart Grid",             "Eletrobras S.A.",       "CTR-2024-007", "CC-ELT-001", 4,  3, "OV-P011", "patricia.gomes", date(2024,5,1),   date(2025,4,30),  True,  False),
]

projs = {}
for (nome, cliente_nome, ctr_cod, cc_cod, prev, atual, ov,
     gestor_u, dt_i, dt_f, ativo, pend) in projetos_data:
    obj, _ = Projeto.objects.get_or_create(
        nome_proj_ntt=nome,
        defaults={
            "id_cliente":        clts[cliente_nome],
            "contrato":          ctrs[ctr_cod],
            "centro_custo":      ccs[cc_cod],
            "qte_pessoas":       prev,
            "qte_pessoas_atual": atual,
            "ov":                ov,
            "gestor":            colabs[gestor_u],
            "dt_inicio":         dt_i,
            "dt_fim":            dt_f,
            "ativo":             ativo,
            "contrato_pend":     pend,
        }
    )
    projs[nome] = obj

print(f"   ✓ {Projeto.objects.count()} projetos")


# ─────────────────────────────────────────────────────────────
# 6. ALOCAÇÕES
# ─────────────────────────────────────────────────────────────
print("\n[6/8] Criando alocações...")

from apps.projetos.models import ColaboradorProjeto

ColaboradorProjeto.objects.all().delete()

alocacoes_data = [
    # (projeto, colaborador, funcao, squad, cc, dt_inicio, dt_fim)

    # Itaú Core Banking
    ("Banco Itaú — Core Banking", "mariana.costa",    "Backend Developer",  "Squad Alpha", "CC-ITU-001", date(2024,2,1),   None),
    ("Banco Itaú — Core Banking", "roberto.alves",    "Tech Lead",          "Squad Alpha", "CC-ITU-001", date(2024,1,15),  None),
    ("Banco Itaú — Core Banking", "pedro.silva",      "QA Engineer",        "Squad Alpha", "CC-ITU-001", date(2024,3,1),   None),
    ("Banco Itaú — Core Banking", "lucas.mendes",     "Frontend Dev",       "Squad Beta",  "CC-ITU-001", date(2024,4,1),   None),
    ("Banco Itaú — Core Banking", "fernanda.souza",   "Backend Developer",  "Squad Beta",  "CC-ITU-001", date(2024,2,15),  None),
    ("Banco Itaú — Core Banking", "beatriz.oliveira", "Junior Dev",         "Squad Beta",  "CC-ITU-001", date(2024,5,1),   date(2024,11,30)),

    # Itaú Digital
    ("Banco Itaú — Digital Transformation", "thiago.barbosa",  "DevOps Engineer", "Plataforma", "CC-ITU-002", date(2024,6,1),  None),
    ("Banco Itaú — Digital Transformation", "camila.torres",   "Data Analyst",    "Dados",      "CC-ITU-002", date(2024,7,1),  None),
    ("Banco Itaú — Digital Transformation", "gabriel.nasc",    "Backend Dev",     "API",        "CC-ITU-002", date(2024,6,15), None),
    ("Banco Itaú — Digital Transformation", "diego.carvalho",  "Frontend Dev",    "UI",         "CC-ITU-002", date(2024,8,1),  None),

    # Bradesco Open Finance
    ("Bradesco — Open Finance", "larissa.freitas",  "Scrum Master",   "Core",    "CC-BRD-001", date(2024,3,1),   None),
    ("Bradesco — Open Finance", "gabriel.nasc",     "Backend Dev",    "Core",    "CC-BRD-001", date(2024,3,15),  date(2024,9,30)),
    ("Bradesco — Open Finance", "beatriz.oliveira", "Junior Dev",     "Core",    "CC-BRD-001", date(2024,12,1),  None),
    ("Bradesco — Open Finance", "lucas.mendes",     "Frontend Dev",   "UI",      "CC-BRD-001", date(2024,4,1),   date(2024,10,31)),

    # Bradesco Data Platform
    ("Bradesco — Data Platform", "camila.torres",   "Data Analyst",   "Analytics", "CC-BRD-002", date(2024,9,1),   None),
    ("Bradesco — Data Platform", "thiago.barbosa",  "DevOps",         "Infra",     "CC-BRD-002", date(2024,10,1),  None),
    ("Bradesco — Data Platform", "mariana.costa",   "Backend Dev",    "ETL",       "CC-BRD-002", date(2024,9,15),  None),
    ("Bradesco — Data Platform", "pedro.silva",     "QA",             "QA",        "CC-BRD-002", date(2024,11,1),  None),

    # Petrobras E&P
    ("Petrobras — E&P Systems", "roberto.alves",   "Arquiteto",      "Plataforma", "CC-PTB-001", date(2023,1,15),  None),
    ("Petrobras — E&P Systems", "fernanda.souza",  "Desenvolvedora", "Backend",    "CC-PTB-001", date(2023,3,1),   None),
    ("Petrobras — E&P Systems", "lucas.mendes",    "Desenvolvedor",  "Frontend",   "CC-PTB-001", date(2023,6,1),   date(2024,3,31)),
    ("Petrobras — E&P Systems", "diego.carvalho",  "Frontend Dev",   "UI",         "CC-PTB-001", date(2023,4,1),   None),
    ("Petrobras — E&P Systems", "larissa.freitas", "Scrum Master",   "Agile",      "CC-PTB-001", date(2023,2,1),   None),
    ("Petrobras — E&P Systems", "gabriel.nasc",    "Backend Sênior", "API",        "CC-PTB-001", date(2024,1,1),   None),
    ("Petrobras — E&P Systems", "beatriz.oliveira","Dev Júnior",     "Backend",    "CC-PTB-001", date(2023,7,1),   date(2024,6,30)),

    # Petrobras Digital Upstream
    ("Petrobras — Digital Upstream", "pedro.silva",    "QA Sênior",   "QA",      "CC-PTB-002", date(2024,6,1),  None),
    ("Petrobras — Digital Upstream", "lucas.mendes",   "Frontend Dev","UI",       "CC-PTB-002", date(2024,7,1),  None),

    # Vale Mining
    ("Vale — Mining Intelligence", "camila.torres",   "Data Scientist", "IA",        "CC-VLE-001", date(2024,4,1),  None),
    ("Vale — Mining Intelligence", "thiago.barbosa",  "MLOps",          "Infra",     "CC-VLE-001", date(2024,5,1),  None),
    ("Vale — Mining Intelligence", "mariana.costa",   "Backend Dev",    "API",       "CC-VLE-001", date(2024,4,15), None),
    ("Vale — Mining Intelligence", "pedro.silva",     "QA",             "QA",        "CC-VLE-001", date(2024,6,1),  date(2024,11,30)),
    ("Vale — Mining Intelligence", "gabriel.nasc",    "Backend Sênior", "Core",      "CC-VLE-001", date(2024,7,1),  None),

    # Embraer Avionics
    ("Embraer — Avionics Software", "roberto.alves",  "Arquiteto",      "Core",    "CC-EMB-001", date(2024,7,1),  None),
    ("Embraer — Avionics Software", "gabriel.nasc",   "Backend Sênior", "Systems", "CC-EMB-001", date(2024,8,1),  date(2024,12,31)),

    # Magalu E-Commerce
    ("Magazine Luiza — E-Commerce Platform", "fernanda.souza",   "Backend Dev",  "Catalogo", "CC-MGL-001", date(2025,1,15), None),
    ("Magazine Luiza — E-Commerce Platform", "diego.carvalho",   "Frontend Dev", "UI/UX",    "CC-MGL-001", date(2025,2,1),  None),
    ("Magazine Luiza — E-Commerce Platform", "beatriz.oliveira", "Dev Júnior",   "Mobile",   "CC-MGL-001", date(2025,3,1),  None),
    ("Magazine Luiza — E-Commerce Platform", "larissa.freitas",  "Scrum Master", "Agile",    "CC-MGL-001", date(2025,1,1),  None),
    ("Magazine Luiza — E-Commerce Platform", "pedro.silva",      "QA Engineer",  "QA",       "CC-MGL-001", date(2025,2,15), None),
    ("Magazine Luiza — E-Commerce Platform", "thiago.barbosa",   "DevOps",       "Infra",    "CC-MGL-001", date(2025,1,15), None),

    # Eletrobras
    ("Eletrobras — Smart Grid", "camila.torres",   "Data Analyst",  "Analytics", "CC-ELT-001", date(2024,5,1),  None),
    ("Eletrobras — Smart Grid", "diego.carvalho",  "Frontend Dev",  "UI",        "CC-ELT-001", date(2024,6,1),  None),
    ("Eletrobras — Smart Grid", "lucas.mendes",    "Backend Dev",   "Core",      "CC-ELT-001", date(2024,5,15), None),
]

criadas = 0
for proj_nome, username, funcao, squad, cc_cod, dt_i, dt_f in alocacoes_data:
    proj   = projs.get(proj_nome)
    colab  = colabs.get(username)
    centro = ccs.get(cc_cod)
    if not proj or not colab or not centro:
        print(f"   ⚠ Skipping: {proj_nome} / {username}")
        continue
    ColaboradorProjeto.objects.create(
        id_proj=proj,
        nome_proj=proj.nome_proj_ntt,
        id_cliente=proj.id_cliente,
        id_colaborador=colab,
        nome_colaborador=colab.nome,
        funcao=funcao,
        squad=squad,
        centro_custo=centro,
        dt_inicio=dt_i,
        dt_fim=dt_f,
    )
    criadas += 1

print(f"   ✓ {criadas} alocações criadas")
print(f"     Ativas: {ColaboradorProjeto.objects.filter(dt_fim__isnull=True).count()}")
print(f"     Encerradas: {ColaboradorProjeto.objects.filter(dt_fim__isnull=False).count()}")


# ─────────────────────────────────────────────────────────────
# 7. NOTEBOOKS
# ─────────────────────────────────────────────────────────────
print("\n[7/8] Criando notebooks...")

from apps.notebooks.models import Notebook, NotebookHistorico

NotebookHistorico.objects.all().delete()
Notebook.objects.all().delete()

notebooks_data = [
    # (serie, eh_ntt, pat_ntt, eh_cli, pat_cli, loc, marca, modelo, ativo, resp_username)
    ("SN-NTT-0001", True,  "PAT-NTT-001", False, "",           "São Paulo",       "Dell",   "Latitude 5540",   True,  "admin"),
    ("SN-NTT-0002", True,  "PAT-NTT-002", False, "",           "São Paulo",       "Lenovo", "ThinkPad E14",    True,  "ana.ferreira"),
    ("SN-NTT-0003", True,  "PAT-NTT-003", False, "",           "Campinas",        "Apple",  "MacBook Pro M3",  True,  "beatriz.oliveira"),
    ("SN-NTT-0004", True,  "PAT-NTT-004", False, "",           "Rio de Janeiro",  "Dell",   "Latitude 7440",   True,  "camila.torres"),
    ("SN-NTT-0005", True,  "PAT-NTT-005", False, "",           "São Paulo",       "HP",     "EliteBook 840",   True,  "carlos.lima"),
    ("SN-NTT-0006", True,  "PAT-NTT-006", False, "",           "Porto Alegre",    "Apple",  "MacBook Air M2",  True,  "gabriel.nasc"),
    ("SN-NTT-0007", True,  "PAT-NTT-007", False, "",           "Curitiba",        "Dell",   "Latitude 5540",   False, None),
    ("SN-NTT-0008", True,  "PAT-NTT-008", False, "",           "São Paulo",       "Lenovo", "ThinkPad T14",    True,  "ricardo"),
    ("SN-CLI-0001", False, "",             True,  "PAT-CLI-001","Itaú SP",         "Dell",   "Latitude 5540",   True,  "diego.carvalho"),
    ("SN-CLI-0002", False, "",             True,  "PAT-CLI-002","Bradesco SP",     "Lenovo", "ThinkPad T14",    True,  "fernanda.souza"),
    ("SN-CLI-0003", False, "",             True,  "PAT-CLI-003","Petrobras RJ",    "HP",     "ProBook 450",     True,  "roberto.alves"),
    ("SN-CLI-0004", False, "",             True,  "PAT-CLI-004","Vale BH",         "Dell",   "Latitude 5530",   True,  "mariana.costa"),
]

nbs = {}
for (serie, eh_ntt, pat_ntt, eh_cli, pat_cli, loc, marca, modelo, ativo, resp_u) in notebooks_data:
    resp = colabs.get(resp_u) if resp_u else None
    obj = Notebook.objects.create(
        numero_serie=serie,
        eh_ntt=eh_ntt,
        patrimonio_ntt=pat_ntt,
        eh_cliente=eh_cli,
        patrimonio_cliente=pat_cli,
        localizacao=loc,
        responsavel=resp,
        marca=marca,
        modelo=modelo,
        ativo=ativo,
    )
    nbs[serie] = obj

print(f"   ✓ {Notebook.objects.count()} notebooks")

# Histórico de trocas
historico_data = [
    # (serie, resp_username, dt_inicio, dt_fim, obs)
    ("SN-NTT-0001", "lucas.mendes",    date(2023,1,10),  date(2023,8,15),  "Notebook novo — Lucas"),
    ("SN-NTT-0001", "pedro.silva",     date(2023,8,16),  date(2024,3,20),  "Transferido para Pedro"),
    ("SN-NTT-0001", "admin",           date(2024,3,21),  None,             "Em uso pelo administrador"),

    ("SN-NTT-0002", "mariana.costa",   date(2022,6,1),   date(2023,6,1),   "Projeto Itaú — Mariana"),
    ("SN-NTT-0002", "fernanda.souza",  date(2023,6,2),   date(2024,1,31),  "Transferido para Fernanda"),
    ("SN-NTT-0002", "ana.ferreira",    date(2024,2,1),   None,             "Retornou para Ana Paula"),

    ("SN-NTT-0003", "fernanda.souza",  date(2023,3,1),   date(2023,11,30), "Petrobras — Fernanda"),
    ("SN-NTT-0003", "beatriz.oliveira",date(2023,12,1),  None,             "Bradesco — Beatriz"),

    ("SN-NTT-0004", "thiago.barbosa",  date(2022,9,1),   date(2023,5,15),  "Vale — Thiago DevOps"),
    ("SN-NTT-0004", "gabriel.nasc",    date(2023,5,16),  date(2024,2,28),  "Transferido para Gabriel"),
    ("SN-NTT-0004", "camila.torres",   date(2024,3,1),   None,             "Camila — dados"),

    ("SN-NTT-0005", "roberto.alves",   date(2022,1,1),   date(2022,12,31), "Roberto Tech Lead"),
    ("SN-NTT-0005", "larissa.freitas", date(2023,1,1),   date(2023,9,30),  "Larissa Scrum Master"),
    ("SN-NTT-0005", "carlos.lima",     date(2023,10,1),  None,             "Diretor Carlos"),

    ("SN-NTT-0006", "diego.carvalho",  date(2024,1,1),   date(2024,7,31),  "Diego — Magalu"),
    ("SN-NTT-0006", "gabriel.nasc",    date(2024,8,1),   None,             "Gabriel — Itaú"),

    ("SN-NTT-0007", "lucas.mendes",    date(2023,2,1),   date(2023,7,31),  "Lucas em uso"),
    ("SN-NTT-0007", "pedro.silva",     date(2023,8,1),   date(2024,6,30),  "Pedro em uso"),
    # inativo — sem responsável atual

    ("SN-NTT-0008", "ana.ferreira",    date(2024,1,1),   date(2024,11,30), "Ana Paula — temporário"),
    ("SN-NTT-0008", "ricardo",         date(2024,12,1),  None,             "Ricardo — uso permanente"),

    ("SN-CLI-0001", "mariana.costa",   date(2023,6,1),   date(2024,1,31),  "Mariana — Itaú"),
    ("SN-CLI-0001", "diego.carvalho",  date(2024,2,1),   None,             "Diego assumiu"),

    ("SN-CLI-0002", "camila.torres",   date(2023,9,1),   date(2024,5,31),  "Camila — Bradesco"),
    ("SN-CLI-0002", "fernanda.souza",  date(2024,6,1),   None,             "Fernanda assumiu"),

    ("SN-CLI-0003", "roberto.alves",   date(2023,1,15),  date(2023,12,31), "Roberto — Petrobras"),
    ("SN-CLI-0003", "pedro.silva",     date(2024,1,1),   date(2024,6,30),  "Pedro assumiu"),
    ("SN-CLI-0003", "roberto.alves",   date(2024,7,1),   None,             "Roberto retornou"),

    ("SN-CLI-0004", "thiago.barbosa",  date(2023,4,1),   date(2024,3,31),  "Thiago — Vale"),
    ("SN-CLI-0004", "mariana.costa",   date(2024,4,1),   None,             "Mariana assumiu — Vale"),
]

hist_criados = 0
for serie, username, dt_i, dt_f, obs in historico_data:
    nb   = nbs.get(serie)
    resp = colabs.get(username)
    if not nb or not resp:
        continue
    NotebookHistorico.objects.create(
        notebook=nb,
        responsavel=resp,
        dt_inicio=dt_i,
        dt_fim=dt_f,
        observacao=obs,
    )
    hist_criados += 1

print(f"   ✓ {hist_criados} registros de histórico de notebooks")


# ─────────────────────────────────────────────────────────────
# 8. RESUMO FINAL
# ─────────────────────────────────────────────────────────────
print("\n[8/8] Resumo final...")

from apps.colaboradores.models import Colaborador
from apps.clientes.models import Cliente
from apps.contratos.models import Contrato
from apps.projetos.models import Projeto, ColaboradorProjeto
from apps.centrocusto.models import CentroCusto
from apps.notebooks.models import Notebook, NotebookHistorico

print(f"""
╔══════════════════════════════════════════╗
║      NTT Data Gestão — Seed Completo     ║
╠══════════════════════════════════════════╣
║  Colaboradores  : {Colaborador.objects.count():>4}                      ║
║  Clientes       : {Cliente.objects.count():>4}                      ║
║  Centros Custo  : {CentroCusto.objects.count():>4}                      ║
║  Contratos      : {Contrato.objects.count():>4}                      ║
║  Projetos       : {Projeto.objects.count():>4}                      ║
║  Alocações      : {ColaboradorProjeto.objects.count():>4}                      ║
║    → Ativas     : {ColaboradorProjeto.objects.filter(dt_fim__isnull=True).count():>4}                      ║
║    → Encerradas : {ColaboradorProjeto.objects.filter(dt_fim__isnull=False).count():>4}                      ║
║  Notebooks      : {Notebook.objects.count():>4}                      ║
║  Hist. Notebooks: {NotebookHistorico.objects.count():>4}                      ║
╠══════════════════════════════════════════╣
║  Usuário principal:                      ║
║    Username : ricardo                    ║
║    Senha    : ricardo@2026               ║
║    Role     : gestor (superadmin)        ║
╚══════════════════════════════════════════╝
""")