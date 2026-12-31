"""Acrescenta ao catálogo do site a Agenda 2027 Estúdio de Beleza (salão, 1 dia por página).

Uso: python3 scripts/adicionar_agenda_salao_2027.py <pasta das imagens>
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_catalog import save_image, ROOT

src = sys.argv[1]
out_dir = os.path.join(ROOT, 'public', 'img', 'p')
cat_path = os.path.join(ROOT, 'src', 'data', 'produtos.json')
data = json.load(open(cat_path, encoding='utf-8'))
cache = {}
slug = 'agenda-salao-de-beleza-2027'
img = lambda f, n: save_image(f, src, out_dir, f'{slug}-{n}', cache)

agenda = {
    'slug': slug, 'nome': 'Agenda 2027 Estúdio de Beleza – 1 Dia por Página', 'categoria': 'agendas',
    'subtitulo': 'Agendamentos, procedimentos e controle financeiro para salão de beleza',
    'descricao': [
        'Feita para a rotina do salão: em cada linha você anota o horário, a cliente, o procedimento, o valor e a forma de pagamento. São 365 páginas diárias, com horários das 7h às 21h.',
        'No fim do dia, o quadro Financeiro mostra as entradas, as saídas e o saldo. No fim do mês, as páginas de Financeiro Mensal e Fechamento Mensal ajudam a conferir os atendimentos e a planejar metas, ações, pacotes e promoções.',
        'Traz ainda calendários de 2027 e 2028 com feriados nacionais, página para os dados do salão, contas e chaves Pix, e páginas para anotações.',
        'Ideal para cabeleireiras, manicures, maquiadoras, esteticistas e designers de sobrancelhas e de cílios, no salão ou em atendimento a domicílio.',
    ],
    'ficha': [['Ano', '2027 (datada)'], ['Formato', 'A5 (14,8 × 21 cm)'], ['Dias', 'um por página (365 dias)'],
              ['Horários', 'das 7h às 21h'], ['Páginas', '400'], ['Encadernação', 'Wire-o']],
    'novo': True, 'destaque': True,
    'variantes': [{'id': slug, 'nome': None, 'preco': 68.9, 'atacado': [], 'peso': 1.0,
                   'dims': {'altura': 6.0, 'largura': 17.0, 'comprimento': 23.0}, 'gtin': None,
                   'imagens': [img('01_capa_agenda_salao_2027.jpg', '0')]}],
    'extras': [img(f, f'interna-{n}') for n, f in enumerate([
        '03_um_dia_por_pagina.jpg', '04_cliente_procedimento_valor.jpg', '05_financeiro_do_dia.jpg',
        '06_fechamento_do_mes.jpg', '07_calendarios_2027_2028.jpg', '08_o_que_tem_dentro.jpg'])],
    'precoMin': 68.9, 'precoMax': 68.9,
}
# a galeria da página corta fotos altas embaixo: a capa vai quadrada, sem recorte da borda branca
from PIL import Image
capa = agenda['variantes'][0]['imagens'][0]
with Image.open(os.path.join(src, '01_capa_agenda_salao_2027.jpg')) as im:
    for lado, chave in ((960, 'src'), (480, 'thumb')):
        im.convert('RGB').resize((lado, lado), Image.LANCZOS).save(os.path.join(ROOT, 'public', capa[chave].lstrip('/')), quality=86)
capa.update(w=960, h=960)

prods = [p for p in data['produtos'] if p['slug'] != slug]
pos = min(i for i, p in enumerate(prods) if p['categoria'] == 'agendas')
prods[pos:pos] = [agenda]
data['produtos'] = prods
json.dump(data, open(cat_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(prods), 'produtos')
