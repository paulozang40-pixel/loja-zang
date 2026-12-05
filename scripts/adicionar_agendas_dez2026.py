"""Acrescenta ao catálogo do site (src/data/produtos.json) a Agenda Mulher Virtuosa 2027
e a Agenda Cristã Masculina 2027 1 Dia por Página, sem refazer o catálogo inteiro.

Uso: python3 scripts/adicionar_agendas_dez2026.py <pasta Mulher Virtuosa> <pasta capas masculinas> <pasta 1DPP>
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_catalog import save_image, ROOT

virtuosa_dir, capas_dir, dpp_dir = sys.argv[1:4]
out_dir = os.path.join(ROOT, 'public', 'img', 'p')
cat_path = os.path.join(ROOT, 'src', 'data', 'produtos.json')
data = json.load(open(cat_path, encoding='utf-8'))
cache = {}


def img(src_root, spec, name):
    return save_image(spec, src_root, out_dir, name, cache)


# ---- Agenda Mulher Virtuosa 2027
slug = 'agenda-mulher-virtuosa-2027'
virtuosa = {
    'slug': slug, 'nome': 'Agenda Mulher Virtuosa 2027', 'categoria': 'agendas',
    'subtitulo': 'Com devocionais, estudos bíblicos e dicas em cada página',
    'descricao': [
        '"Mulher virtuosa, quem a achará?" (Provérbios 31.10). A Agenda Mulher Virtuosa 2027 acompanha a mulher cristã o ano todo: organizar compromissos, cuidar do lar e da família e separar um momento diário com Deus.',
        'Em cada página dos dias há um conteúdo curto e direto: um devocional, uma dica prática, um estudo bíblico, a história de uma mulher da Bíblia ou uma oração. São 186 conteúdos ao longo do ano.',
        'Traz calendários 2027 e 2028, feriados e datas cristãs, as 7 virtudes de Provérbios 31, metas do ano, abertura e fechamento de cada mês com controle das finanças do lar, cardápio da semana, pedidos de oração e aniversariantes.',
        'Visual floral delicado (rosa, vinho, dourado e verde), letra grande, abas coloridas com o nome do mês e encadernação wire-o, que abre totalmente plana.',
    ],
    'ficha': [['Ano', '2027 (datada)'], ['Formato', 'A5 (14,8 × 21 cm)'], ['Páginas', '252, coloridas'],
              ['Dias', 'dois por página'], ['Encadernação', 'Wire-o'], ['Organização', 'Pr. Paulo Zang'],
              ['Textos bíblicos', 'Almeida Revista e Corrigida']],
    'novo': True, 'destaque': True,
    'variantes': [{
        'id': slug, 'nome': None, 'preco': 54.9, 'atacado': [], 'peso': 0.45,
        'dims': {'altura': 3.0, 'largura': 17.0, 'comprimento': 23.0}, 'gtin': None,
        'imagens': [img(virtuosa_dir, '01_capa_wireo.jpg', f'{slug}-0')],
    }],
    'extras': [img(virtuosa_dir, f, f'{slug}-extra-{n}') for n, f in enumerate([
        '02_capa_frente_quadrada.jpg', '09_o_que_tem_dentro.jpg', '03_dois_dias_por_pagina.jpg', '04_devocionais_e_dicas.jpg',
        '05_abertura_do_mes.jpg', '06_calendarios_e_feriados.jpg', '07_virtudes_e_metas.jpg', '08_paginas_uteis.jpg'])],
}

# ---- Agenda Cristã Masculina 2027 – 1 dia por página
slug = 'agenda-crista-masculina-2027-1-dia-por-pagina'
capas = [
    ('leao-seja-forte-e-corajoso', 'Leão Seja Forte e Corajoso', 'M01_capa_leao_seja_forte_e_corajoso.jpg'),
    ('seja-forte-e-corajoso-azul', 'Seja Forte e Corajoso Azul', 'M02_capa_seja_forte_e_corajoso_azul.jpg'),
    ('escudo-da-fe', 'Escudo da Fé', 'M03_capa_escudo_da_fe.jpg'),
    ('jesus-nome-acima-de-todo-nome', 'Jesus, Nome Acima de Todo Nome', 'M04_capa_jesus_nome_acima_de_todo_nome.jpg'),
    ('jesus-salva', 'Jesus Salva', 'M05_capa_jesus_salva.jpg'),
    ('tudo-posso', 'Tudo Posso', 'M06_capa_tudo_posso.jpg'),
    ('leao-aquarela', 'Leão Aquarela', 'M07_capa_leao_aquarela.jpg'),
    ('leao-colorido', 'Leão Colorido', 'M08_capa_leao_colorido.jpg'),
]
dpp = {
    'slug': slug, 'nome': 'Agenda Cristã Masculina 2027 – 1 Dia por Página', 'categoria': 'agendas',
    'subtitulo': 'Uma página inteira para cada dia, com versículo bíblico',
    'descricao': [
        'Para o homem que tem muitos compromissos e quer espaço de verdade para anotar: cada dia de 2027 tem uma página inteira, com data impressa, horários das 7h às 20h e um versículo bíblico diferente no rodapé.',
        'Encadernação wire-o, que abre totalmente e facilita a escrita, e capa laminada resistente, em 8 modelos masculinos. Formato A5, fácil de levar na pasta ou na mochila.',
        'Um presente para pastores, presbíteros, diáconos, líderes, profissionais e irmãos da igreja.',
    ],
    'ficha': [['Ano', '2027 (datada)'], ['Formato', 'A5 (14,8 × 21 cm)'], ['Dias', 'um por página (365 dias)'],
              ['Horários', 'das 7h às 20h'], ['Encadernação', 'Wire-o'], ['Capa', 'Laminada']],
    'novo': True, 'destaque': True,
    'variantes': [{
        'id': f'{slug}--{key}', 'nome': nome, 'preco': 64.9, 'atacado': [], 'peso': 1.0,
        'dims': {'altura': 6.0, 'largura': 17.0, 'comprimento': 23.0}, 'gtin': None,
        'imagens': [img(capas_dir, arq, f'{slug}-{key}-0')],
    } for key, nome, arq in capas],
    'extras': [img(dpp_dir, f, f'{slug}-extra-{n}') for n, f in enumerate(
        ['02_um_dia_por_pagina.jpg', '03_pagina_do_dia.jpg', '04_o_que_tem.jpg'])],
}

for p in (virtuosa, dpp):
    p['precoMin'] = min(v['preco'] for v in p['variantes'])
    p['precoMax'] = max(v['preco'] for v in p['variantes'])

prods = [p for p in data['produtos'] if p['slug'] not in (virtuosa['slug'], dpp['slug'])]
# entra logo depois das agendas 2027 que já existem
pos = max(i for i, p in enumerate(prods) if p['slug'].startswith('agenda-crista-masculina-2027')) + 1
prods[pos:pos] = [dpp, virtuosa]
data['produtos'] = prods
json.dump(data, open(cat_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(prods), 'produtos')
