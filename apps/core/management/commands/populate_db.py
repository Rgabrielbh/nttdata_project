"""
Script de população completa do sistema NTT Data Gestão.
Salve em: apps/core/management/commands/populate_db.py

Uso:
    docker exec -it nttdata_project-web-1 python manage.py populate_db
"""

import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from django.contrib.auth.hashers import make_password


class Command(BaseCommand):
    help = "Popula o banco com dados de exemplo completos"

    def handle(self, *args, **kwargs):
        self.stdout.write("🚀 Iniciando população do banco...")
        self._criar_colaboradores()
        self._criar_clientes()
        self._criar_centros_custo()
        self._criar_contratos()
        self._criar_projetos()
        self._criar_alocacoes()
        self._criar_notebooks()
        self.stdout.write(self.style.SUCCESS("✅ Banco populado com sucesso!"))

    # ─────────────────────────────────────────────────────────────────────────
    # COLABORADORES
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_colaboradores(self):
        from apps.colaboradores.models import Colaborador

        self.stdout.write("  → Criando colaboradores...")

        dados = [
            # (nome, username, email, cargo, funcao, role, cidade, estado)
            ("Ana Paula Ferreira",    "ana.ferreira",    "ana.ferreira@nttdata.com",    "Gerente de Projetos",   "Gerente",          "gestor",          "São Paulo",       "SP"),
            ("Carlos Eduardo Lima",  "carlos.lima",     "carlos.lima@nttdata.com",     "Diretor de Tecnologia", "Diretor",          "diretor",         "São Paulo",       "SP"),
            ("Mariana Costa",        "mariana.costa",   "mariana.costa@nttdata.com",   "Analista Sênior",       "Desenvolvedora",   "operador",        "Campinas",        "SP"),
            ("Roberto Alves",        "roberto.alves",   "roberto.alves@nttdata.com",   "Tech Lead",             "Arquiteto",        "gerente_projeto",  "Rio de Janeiro",  "RJ"),
            ("Fernanda Souza",       "fernanda.souza",  "fernanda.souza@nttdata.com",  "Analista Pleno",        "Desenvolvedora",   "operador",        "Belo Horizonte",  "MG"),
            ("Lucas Mendes",         "lucas.mendes",    "lucas.mendes@nttdata.com",    "Analista Júnior",       "Desenvolvedor",    "operador",        "Porto Alegre",    "RS"),
            ("Juliana Ramos",        "juliana.ramos",   "juliana.ramos@nttdata.com",   "Gerente de Contas",     "Gerente",          "gestor",          "São Paulo",       "SP"),
            ("Pedro Henrique Silva", "pedro.silva",     "pedro.silva@nttdata.com",     "Analista Sênior",       "QA Engineer",      "operador",        "Curitiba",        "PR"),
            ("Camila Torres",        "camila.torres",   "camila.torres@nttdata.com",   "Analista Pleno",        "Data Analyst",     "operador",        "São Paulo",       "SP"),
            ("Thiago Barbosa",       "thiago.barbosa",  "thiago.barbosa@nttdata.com",  "Especialista",          "DevOps",           "operador",        "Recife",          "PE"),
            ("Beatriz Oliveira",     "beatriz.oliveira","beatriz.oliveira@nttdata.com","Analista Júnior",       "Desenvolvedora",   "operador",        "Fortaleza",       "CE"),
            ("Gabriel Nascimento",   "gabriel.nasc",    "gabriel.nasc@nttdata.com",    "Analista Sênior",       "Backend Dev",      "operador",        "São Paulo",       "SP"),
            ("Larissa Freitas",      "larissa.freitas", "larissa.freitas@nttdata.com", "Coordenadora",          "Scrum Master",     "gerente_projeto",  "Brasília",        "DF"),
            ("Diego Carvalho",       "diego.carvalho",  "diego.carvalho@nttdata.com",  "Analista Pleno",        "Frontend Dev",     "operador",        "Salvador",        "BA"),
            ("Patrícia Gomes",       "patricia.gomes",  "patricia.gomes@nttdata.com",  "Gerente Sênior",        "Gestora",          "gestor",          "São Paulo",       "SP"),
        ]

        colaboradores = []
        for i, (nome, username, email, cargo, funcao, role, cidade, estado) in enumerate(dados):
            if Colaborador.objects.filter(username=username).exists():
                colaboradores.append(Colaborador.objects.get(username=username))
                continue
            dt_admissao = date(2020, 1, 1) + timedelta(days=random.randint(0, 1000))
            c = Colaborador.objects.create(
                username=username,
                email=email,
                nome=nome,
                cargo=cargo,
                funcao=funcao,
                role=role,
                cidade=cidade,
                estado=estado,
                matricula=f"NTT{str(i+1).zfill(4)}",
                dt_admissao=dt_admissao,
                status="ativo",
                password=make_password("NTTData@2024"),
                is_active=True,
            )
            colaboradores.append(c)

        # Definir gestores diretos
        diretor  = Colaborador.objects.get(username="carlos.lima")
        gestor1  = Colaborador.objects.get(username="ana.ferreira")
        gestor2  = Colaborador.objects.get(username="juliana.ramos")
        gestor3  = Colaborador.objects.get(username="patricia.gomes")

        gestor1.gestor_direto = diretor
        gestor2.gestor_direto = diretor
        gestor3.gestor_direto = diretor
        gestor1.save(); gestor2.save(); gestor3.save()

        for username in ["mariana.costa","roberto.alves","fernanda.souza","lucas.mendes","pedro.silva"]:
            c = Colaborador.objects.get(username=username)
            c.gestor_direto = gestor1
            c.save()

        for username in ["camila.torres","thiago.barbosa","beatriz.oliveira"]:
            c = Colaborador.objects.get(username=username)
            c.gestor_direto = gestor2
            c.save()

        for username in ["gabriel.nasc","larissa.freitas","diego.carvalho"]:
            c = Colaborador.objects.get(username=username)
            c.gestor_direto = gestor3
            c.save()

        self.stdout.write(f"     {Colaborador.objects.count()} colaboradores criados.")

    # ─────────────────────────────────────────────────────────────────────────
    # CLIENTES
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_clientes(self):
        from apps.clientes.models import Cliente
        from apps.colaboradores.models import Colaborador

        self.stdout.write("  → Criando clientes...")

        gestor1 = Colaborador.objects.get(username="ana.ferreira")
        gestor2 = Colaborador.objects.get(username="juliana.ramos")
        gestor3 = Colaborador.objects.get(username="patricia.gomes")

        dados = [
            ("Banco Itaú S.A.",           "60.701.190/0001-04", gestor1),
            ("Bradesco S.A.",              "60.746.948/0001-12", gestor1),
            ("Petrobras S.A.",             "33.000.167/0001-01", gestor2),
            ("Vale S.A.",                  "33.592.510/0001-54", gestor2),
            ("Embraer S.A.",               "07.689.002/0001-89", gestor3),
            ("Magazine Luiza S.A.",        "47.960.950/0001-21", gestor3),
        ]

        self.clientes = []
        for nome, cnpj, resp in dados:
            obj, _ = Cliente.objects.get_or_create(
                cnpj=cnpj,
                defaults={"nome": nome, "resp_nttdata": resp}
            )
            self.clientes.append(obj)

        self.stdout.write(f"     {Cliente.objects.count()} clientes criados.")

    # ─────────────────────────────────────────────────────────────────────────
    # CENTROS DE CUSTO
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_centros_custo(self):
        from apps.centrocusto.models import CentroCusto
        from apps.clientes.models import Cliente

        self.stdout.write("  → Criando centros de custo...")

        itau    = Cliente.objects.get(cnpj="60.701.190/0001-04")
        brad    = Cliente.objects.get(cnpj="60.746.948/0001-12")
        petro   = Cliente.objects.get(cnpj="33.000.167/0001-01")
        vale    = Cliente.objects.get(cnpj="33.592.510/0001-54")
        embraer = Cliente.objects.get(cnpj="07.689.002/0001-89")
        magalu  = Cliente.objects.get(cnpj="47.960.950/0001-21")

        dados = [
            ("CC-ITU-001", "Itaú — Core Banking",           itau),
            ("CC-ITU-002", "Itaú — Digital Transformation", itau),
            ("CC-BRD-001", "Bradesco — Open Finance",       brad),
            ("CC-BRD-002", "Bradesco — Data Platform",      brad),
            ("CC-PTB-001", "Petrobras — E&P Systems",       petro),
            ("CC-VLE-001", "Vale — Mining Intelligence",    vale),
            ("CC-EMB-001", "Embraer — Avionics Software",   embraer),
            ("CC-MGL-001", "Magalu — E-Commerce Platform",  magalu),
            ("CC-INT-001", "Interno — P&D NTT Data",        None),
            ("CC-INT-002", "Interno — Infraestrutura",      None),
        ]

        self.centros = []
        for codigo, descricao, cliente in dados:
            obj, _ = CentroCusto.objects.get_or_create(
                codigo=codigo,
                defaults={"descricao": descricao, "cliente": cliente, "ativo": True}
            )
            self.centros.append(obj)

        self.stdout.write(f"     {CentroCusto.objects.count()} centros de custo criados.")

    # ─────────────────────────────────────────────────────────────────────────
    # CONTRATOS
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_contratos(self):
        from apps.contratos.models import Contrato
        from apps.clientes.models import Cliente

        self.stdout.write("  → Criando contratos...")

        itau    = Cliente.objects.get(cnpj="60.701.190/0001-04")
        brad    = Cliente.objects.get(cnpj="60.746.948/0001-12")
        petro   = Cliente.objects.get(cnpj="33.000.167/0001-01")
        vale    = Cliente.objects.get(cnpj="33.592.510/0001-54")
        embraer = Cliente.objects.get(cnpj="07.689.002/0001-89")
        magalu  = Cliente.objects.get(cnpj="47.960.950/0001-21")

        dados = [
            ("CTR-2024-001", itau,    50, date(2024, 1, 1),  date(2025, 12, 31), True,  "OV-2024-001"),
            ("CTR-2024-002", itau,    30, date(2024, 6, 1),  date(2026, 5, 31),  True,  "OV-2024-002"),
            ("CTR-2024-003", brad,    40, date(2024, 3, 1),  date(2025, 2, 28),  False, "OV-2024-003"),
            ("CTR-2024-004", brad,    20, date(2024, 9, 1),  date(2026, 8, 31),  True,  "OV-2024-004"),
            ("CTR-2023-001", petro,   60, date(2023, 1, 1),  date(2025, 12, 31), True,  "OV-2023-001"),
            ("CTR-2024-005", vale,    35, date(2024, 4, 1),  date(2026, 3, 31),  True,  "OV-2024-005"),
            ("CTR-2024-006", embraer, 25, date(2024, 7, 1),  date(2025, 6, 30),  False, "OV-2024-006"),
            ("CTR-2025-001", magalu,  45, date(2025, 1, 1),  date(2026, 12, 31), True,  "OV-2025-001"),
        ]

        self.contratos = []
        for codigo, cliente, fte, dt_inicio, dt_fim, renova, ov in dados:
            obj, _ = Contrato.objects.get_or_create(
                codigo=codigo,
                defaults={
                    "cliente": cliente,
                    "fte": fte,
                    "dt_inicio": dt_inicio,
                    "dt_fim": dt_fim,
                    "renova": renova,
                    "ov_anterior": ov,
                    "contato_pre_vendas": "Vendas NTT Data",
                    "gerente_conta": "Gerência Comercial",
                }
            )
            self.contratos.append(obj)

        self.stdout.write(f"     {Contrato.objects.count()} contratos criados.")

    # ─────────────────────────────────────────────────────────────────────────
    # PROJETOS
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_projetos(self):
        from apps.projetos.models import Projeto
        from apps.clientes.models import Cliente
        from apps.contratos.models import Contrato
        from apps.centrocusto.models import CentroCusto
        from apps.colaboradores.models import Colaborador

        self.stdout.write("  → Criando projetos...")

        gestor1 = Colaborador.objects.get(username="ana.ferreira")
        gestor2 = Colaborador.objects.get(username="juliana.ramos")
        gestor3 = Colaborador.objects.get(username="patricia.gomes")

        itau    = Cliente.objects.get(cnpj="60.701.190/0001-04")
        brad    = Cliente.objects.get(cnpj="60.746.948/0001-12")
        petro   = Cliente.objects.get(cnpj="33.000.167/0001-01")
        vale    = Cliente.objects.get(cnpj="33.592.510/0001-54")
        embraer = Cliente.objects.get(cnpj="07.689.002/0001-89")
        magalu  = Cliente.objects.get(cnpj="47.960.950/0001-21")

        ctr1 = Contrato.objects.get(codigo="CTR-2024-001")
        ctr2 = Contrato.objects.get(codigo="CTR-2024-002")
        ctr3 = Contrato.objects.get(codigo="CTR-2024-003")
        ctr4 = Contrato.objects.get(codigo="CTR-2024-004")
        ctr5 = Contrato.objects.get(codigo="CTR-2023-001")
        ctr6 = Contrato.objects.get(codigo="CTR-2024-005")
        ctr7 = Contrato.objects.get(codigo="CTR-2024-006")
        ctr8 = Contrato.objects.get(codigo="CTR-2025-001")

        cc1 = CentroCusto.objects.get(codigo="CC-ITU-001")
        cc2 = CentroCusto.objects.get(codigo="CC-ITU-002")
        cc3 = CentroCusto.objects.get(codigo="CC-BRD-001")
        cc4 = CentroCusto.objects.get(codigo="CC-BRD-002")
        cc5 = CentroCusto.objects.get(codigo="CC-PTB-001")
        cc6 = CentroCusto.objects.get(codigo="CC-VLE-001")
        cc7 = CentroCusto.objects.get(codigo="CC-EMB-001")
        cc8 = CentroCusto.objects.get(codigo="CC-MGL-001")

        dados = [
            # (nome, cliente, contrato, cc, previsto, atual, ov, gestor, dt_inicio, dt_fim, ativo)
            ("Banco Itaú — Core Banking",            itau,    ctr1, cc1, 8,  6, "OV-P001", gestor1, date(2024, 1, 15),  date(2025, 12, 31), True),
            ("Banco Itaú — Digital Transformation",  itau,    ctr2, cc2, 5,  4, "OV-P002", gestor1, date(2024, 6, 1),   date(2026, 5, 31),  True),
            ("Bradesco — Open Finance",               brad,    ctr3, cc3, 6,  3, "OV-P003", gestor2, date(2024, 3, 1),   date(2025, 2, 28),  True),
            ("Bradesco — Data Platform",              brad,    ctr4, cc4, 4,  4, "OV-P004", gestor2, date(2024, 9, 1),   date(2026, 8, 31),  True),
            ("Petrobras — E&P Systems",               petro,   ctr5, cc5, 10, 7, "OV-P005", gestor3, date(2023, 1, 1),   date(2025, 12, 31), True),
            ("Vale — Mining Intelligence",            vale,    ctr6, cc6, 6,  5, "OV-P006", gestor3, date(2024, 4, 1),   date(2026, 3, 31),  True),
            ("Embraer — Avionics Software",           embraer, ctr7, cc7, 4,  2, "OV-P007", gestor1, date(2024, 7, 1),   date(2025, 6, 30),  True),
            ("Magazine Luiza — E-Commerce Platform",  magalu,  ctr8, cc8, 8,  6, "OV-P008", gestor2, date(2025, 1, 1),   date(2026, 12, 31), True),
        ]

        self.projetos = []
        for nome, cliente, contrato, cc, prev, atual, ov, gestor, dt_inicio, dt_fim, ativo in dados:
            obj, _ = Projeto.objects.get_or_create(
                nome_proj_ntt=nome,
                defaults={
                    "id_cliente": cliente,
                    "contrato": contrato,
                    "centro_custo": cc,
                    "qte_pessoas": prev,
                    "qte_pessoas_atual": atual,
                    "ov": ov,
                    "gestor": gestor,
                    "dt_inicio": dt_inicio,
                    "dt_fim": dt_fim,
                    "ativo": ativo,
                    "contrato_pend": False,
                }
            )
            self.projetos.append(obj)

        self.stdout.write(f"     {Projeto.objects.count()} projetos criados.")

    # ─────────────────────────────────────────────────────────────────────────
    # ALOCAÇÕES
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_alocacoes(self):
        from apps.projetos.models import Projeto, ColaboradorProjeto
        from apps.colaboradores.models import Colaborador
        from apps.centrocusto.models import CentroCusto

        self.stdout.write("  → Criando alocações...")

        colab = {c.username: c for c in Colaborador.objects.all()}
        proj  = {p.nome_proj_ntt: p for p in Projeto.objects.select_related("id_cliente", "centro_custo")}
        cc    = {c.codigo: c for c in CentroCusto.objects.all()}

        # (projeto_nome, colaborador_username, funcao, squad, centro_custo_codigo, dt_inicio, dt_fim)
        alocacoes = [
            # Itaú Core Banking
            ("Banco Itaú — Core Banking",           "mariana.costa",   "Backend Developer", "Squad Alpha", "CC-ITU-001", date(2024, 2, 1),  None),
            ("Banco Itaú — Core Banking",           "roberto.alves",   "Tech Lead",         "Squad Alpha", "CC-ITU-001", date(2024, 1, 15), None),
            ("Banco Itaú — Core Banking",           "pedro.silva",     "QA Engineer",       "Squad Alpha", "CC-ITU-001", date(2024, 3, 1),  None),
            ("Banco Itaú — Core Banking",           "lucas.mendes",    "Frontend Dev",      "Squad Beta",  "CC-ITU-001", date(2024, 4, 1),  None),
            ("Banco Itaú — Core Banking",           "fernanda.souza",  "Backend Developer", "Squad Beta",  "CC-ITU-001", date(2024, 2, 15), None),
            ("Banco Itaú — Core Banking",           "beatriz.oliveira","Junior Dev",        "Squad Beta",  "CC-ITU-001", date(2024, 5, 1),  date(2024, 11, 30)),

            # Itaú Digital Transformation
            ("Banco Itaú — Digital Transformation", "thiago.barbosa",  "DevOps Engineer",   "Plataforma",  "CC-ITU-002", date(2024, 6, 1),  None),
            ("Banco Itaú — Digital Transformation", "camila.torres",   "Data Analyst",      "Dados",       "CC-ITU-002", date(2024, 7, 1),  None),
            ("Banco Itaú — Digital Transformation", "gabriel.nasc",    "Backend Dev",       "API",         "CC-ITU-002", date(2024, 6, 15), None),
            ("Banco Itaú — Digital Transformation", "diego.carvalho",  "Frontend Dev",      "UI",          "CC-ITU-002", date(2024, 8, 1),  None),

            # Bradesco Open Finance
            ("Bradesco — Open Finance",             "larissa.freitas", "Scrum Master",      "Core",        "CC-BRD-001", date(2024, 3, 1),  None),
            ("Bradesco — Open Finance",             "gabriel.nasc",    "Backend Dev",       "Core",        "CC-BRD-001", date(2024, 3, 15), None),
            ("Bradesco — Open Finance",             "beatriz.oliveira","Junior Dev",        "Core",        "CC-BRD-001", date(2024, 12, 1), None),

            # Bradesco Data Platform
            ("Bradesco — Data Platform",            "camila.torres",   "Data Analyst",      "Analytics",   "CC-BRD-002", date(2024, 9, 1),  None),
            ("Bradesco — Data Platform",            "thiago.barbosa",  "DevOps",            "Infra",       "CC-BRD-002", date(2024, 10, 1), None),
            ("Bradesco — Data Platform",            "mariana.costa",   "Backend Dev",       "ETL",         "CC-BRD-002", date(2024, 9, 15), None),
            ("Bradesco — Data Platform",            "pedro.silva",     "QA",                "QA",          "CC-BRD-002", date(2024, 11, 1), None),

            # Petrobras E&P
            ("Petrobras — E&P Systems",             "roberto.alves",   "Arquiteto",         "Plataforma",  "CC-PTB-001", date(2023, 1, 15), None),
            ("Petrobras — E&P Systems",             "fernanda.souza",  "Desenvolvedora",    "Backend",     "CC-PTB-001", date(2023, 3, 1),  None),
            ("Petrobras — E&P Systems",             "lucas.mendes",    "Desenvolvedor",     "Frontend",    "CC-PTB-001", date(2023, 6, 1),  None),
            ("Petrobras — E&P Systems",             "diego.carvalho",  "Frontend Dev",      "UI",          "CC-PTB-001", date(2023, 4, 1),  None),
            ("Petrobras — E&P Systems",             "larissa.freitas", "Scrum Master",      "Agile",       "CC-PTB-001", date(2023, 2, 1),  None),
            ("Petrobras — E&P Systems",             "beatriz.oliveira","Dev Júnior",        "Backend",     "CC-PTB-001", date(2023, 7, 1),  date(2024, 6, 30)),
            ("Petrobras — E&P Systems",             "gabriel.nasc",    "Backend Sênior",    "API",         "CC-PTB-001", date(2024, 1, 1),  None),

            # Vale Mining
            ("Vale — Mining Intelligence",          "camila.torres",   "Data Scientist",    "IA",          "CC-VLE-001", date(2024, 4, 1),  None),
            ("Vale — Mining Intelligence",          "thiago.barbosa",  "MLOps",             "Infra",       "CC-VLE-001", date(2024, 5, 1),  None),
            ("Vale — Mining Intelligence",          "mariana.costa",   "Backend Dev",       "API",         "CC-VLE-001", date(2024, 4, 15), None),
            ("Vale — Mining Intelligence",          "pedro.silva",     "QA",                "QA",          "CC-VLE-001", date(2024, 6, 1),  None),
            ("Vale — Mining Intelligence",          "lucas.mendes",    "Frontend Dev",      "Dashboard",   "CC-VLE-001", date(2024, 7, 1),  None),

            # Embraer Avionics
            ("Embraer — Avionics Software",         "roberto.alves",   "Arquiteto",         "Core",        "CC-EMB-001", date(2024, 7, 1),  None),
            ("Embraer — Avionics Software",         "gabriel.nasc",    "Backend Sênior",    "Systems",     "CC-EMB-001", date(2024, 8, 1),  None),

            # Magalu E-Commerce
            ("Magazine Luiza — E-Commerce Platform","fernanda.souza",  "Backend Dev",       "Catalogo",    "CC-MGL-001", date(2025, 1, 15), None),
            ("Magazine Luiza — E-Commerce Platform","diego.carvalho",  "Frontend Dev",      "UI/UX",       "CC-MGL-001", date(2025, 2, 1),  None),
            ("Magazine Luiza — E-Commerce Platform","beatriz.oliveira","Dev Júnior",        "Mobile",      "CC-MGL-001", date(2025, 3, 1),  None),
            ("Magazine Luiza — E-Commerce Platform","larissa.freitas", "Scrum Master",      "Agile",       "CC-MGL-001", date(2025, 1, 1),  None),
            ("Magazine Luiza — E-Commerce Platform","pedro.silva",     "QA Engineer",       "QA",          "CC-MGL-001", date(2025, 2, 15), None),
            ("Magazine Luiza — E-Commerce Platform","thiago.barbosa",  "DevOps",            "Infra",       "CC-MGL-001", date(2025, 1, 15), None),
        ]

        criadas = 0
        for proj_nome, username, funcao, squad, cc_codigo, dt_inicio, dt_fim in alocacoes:
            projeto    = proj.get(proj_nome)
            colaborador = colab.get(username)
            centro      = cc.get(cc_codigo)

            if not projeto or not colaborador or not centro:
                self.stdout.write(f"     ⚠ Skipping {proj_nome} / {username}")
                continue

            existe = ColaboradorProjeto.objects.filter(
                id_proj=projeto,
                id_colaborador=colaborador,
                dt_inicio=dt_inicio,
            ).exists()

            if existe:
                continue

            ColaboradorProjeto.objects.create(
                id_proj=projeto,
                nome_proj=projeto.nome_proj_ntt,
                id_cliente=projeto.id_cliente,
                id_colaborador=colaborador,
                nome_colaborador=colaborador.nome,
                funcao=funcao,
                squad=squad,
                centro_custo=centro,
                dt_inicio=dt_inicio,
                dt_fim=dt_fim,
            )
            criadas += 1

        self.stdout.write(f"     {criadas} alocações criadas.")

    # ─────────────────────────────────────────────────────────────────────────
    # NOTEBOOKS
    # ─────────────────────────────────────────────────────────────────────────
    def _criar_notebooks(self):
        from apps.notebooks.models import Notebook
        from apps.colaboradores.models import Colaborador

        self.stdout.write("  → Criando notebooks...")

        colabs = list(Colaborador.objects.filter(status="ativo").order_by("nome"))

        dados = [
            ("SN-NTT-0001", True,  "PAT-NTT-001", False, "",            "São Paulo",      "Dell",   "Latitude 5540",   True),
            ("SN-NTT-0002", True,  "PAT-NTT-002", False, "",            "São Paulo",      "Lenovo", "ThinkPad E14",    True),
            ("SN-NTT-0003", True,  "PAT-NTT-003", False, "",            "Campinas",       "Apple",  "MacBook Pro M3",  True),
            ("SN-NTT-0004", True,  "PAT-NTT-004", False, "",            "Rio de Janeiro", "Dell",   "Latitude 7440",   True),
            ("SN-NTT-0005", True,  "PAT-NTT-005", False, "",            "São Paulo",      "HP",     "EliteBook 840",   True),
            ("SN-CLI-0001", False, "",             True,  "PAT-CLI-001", "Itaú SP",        "Dell",   "Latitude 5540",   True),
            ("SN-CLI-0002", False, "",             True,  "PAT-CLI-002", "Bradesco SP",    "Lenovo", "ThinkPad T14",    True),
            ("SN-CLI-0003", False, "",             True,  "PAT-CLI-003", "Petrobras RJ",   "HP",     "ProBook 450",     True),
            ("SN-NTT-0006", True,  "PAT-NTT-006", False, "",            "Porto Alegre",   "Apple",  "MacBook Air M2",  True),
            ("SN-NTT-0007", True,  "PAT-NTT-007", False, "",            "Curitiba",       "Dell",   "Latitude 5540",   False),
        ]

        criados = 0
        for i, (serie, ntt, pat_ntt, cli, pat_cli, loc, marca, modelo, ativo) in enumerate(dados):
            if Notebook.objects.filter(numero_serie=serie).exists():
                continue
            resp = colabs[i % len(colabs)] if ativo else None
            Notebook.objects.create(
                numero_serie=serie,
                eh_ntt=ntt,
                patrimonio_ntt=pat_ntt,
                eh_cliente=cli,
                patrimonio_cliente=pat_cli,
                localizacao=loc,
                responsavel=resp,
                marca=marca,
                modelo=modelo,
                ativo=ativo,
            )
            criados += 1

        self.stdout.write(f"{criados} notebooks criados.")