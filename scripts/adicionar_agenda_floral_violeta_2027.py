"""Acrescenta ao catálogo do site a Agenda Cristã Feminina Floral Violeta 2027 (3 capas, 2 dias por página).

Uso: python3 scripts/adicionar_agenda_floral_violeta_2027.py <pasta das imagens>
"""
import json, os, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_catalog import save_image, ROOT

src = sys.argv[1]
out_dir = os.path.join(ROOT, 'public', 'img', 'p')
cat_path = os.path.join(ROOT, 'src', 'data', 'produtos.json')
data = json.load(open(cat_path, encoding='utf-8'))
cache = {}
slug = 'agenda-crista-feminina-floral-violeta-2027'
img = lambda f, n: save_image(f, src, out_dir, f'{slug}-{n}', cache)


def capa(arquivo, nome):
    # a galeria corta fotos altas embaixo: a capa vai quadrada, sem recorte da borda branca
    r = img(arquivo, f'{nome}-0')
    with Image.open(os.path.join(src, arquivo)) as im:
        for lado, chave in ((960, 'src'), (480, 'thumb')):
            im.convert('RGB').resize((lado, lado), Image.LANCZOS).save(os.path.join(ROOT, 'public', r[chave].lstrip('/')), quality=86)
    r.update(w=960, h=960)
    return r


agenda = {
    'slug': slug, 'nome': 'Agenda Cristã Feminina Floral Violeta 2027', 'categoria': 'agendas',
    'subtitulo': 'Dois dias por página, com um versículo para cada dia',
    'descricao': [
        'Flores em aquarela em todas as páginas diárias, linhas para anotar compromissos e um versículo bíblico para cada um dos 365 dias de 2027. São dois dias por página, com data e dia da semana.',
        'Traz calendários de 2027 e 2028 com feriados nacionais, abertura ilustrada em cada mês, datas importantes, contatos, dados pessoais e espaços para anotações.',
        'Escolha entre três capas: Rosa Violeta, Floral Aquarela e Borboleta. Um presente para mães, amigas, pastoras, líderes e irmãs da igreja.',
    ],
    'ficha': [['Ano', '2027 (datada)'], ['Formato', 'A5 (14,8 × 21 cm)'], ['Dias', 'dois por página'],
              ['Páginas', '222'], ['Encadernação', 'Wire-o']],
    'novo': True, 'destaque': True,
    'variantes': [{'id': f'{slug}--{k}', 'nome': nome, 'preco': 44.9, 'atacado': [], 'peso': 0.4,
                   'dims': {'altura': 8.0, 'largura': 16.0, 'comprimento': 23.0}, 'gtin': None,
                   'imagens': [capa(arq, k)]}
                  for k, nome, arq in (('rosa-violeta', 'Rosa Violeta', '01_capa_rosa_violeta.jpg'),
                                       ('floral-aquarela', 'Floral Aquarela', '02_capa_floral_aquarela.jpg'),
                                       ('borboleta', 'Borboleta', '03_capa_borboleta.jpg'))],
    'extras': [img(f, f'extra-{n}') for n, f in enumerate([
        '05_dois_dias_por_pagina.jpg', '06_versiculo_por_dia.jpg', '07_calendarios_2027_2028.jpg', '08_o_que_tem_dentro.jpg'])],
    'precoMin': 44.9, 'precoMax': 44.9,
}

prods = [p for p in data['produtos'] if p['slug'] != slug]
pos = min(i for i, p in enumerate(prods) if p['categoria'] == 'agendas')
prods[pos:pos] = [agenda]
data['produtos'] = prods
json.dump(data, open(cat_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(prods), 'produtos')
