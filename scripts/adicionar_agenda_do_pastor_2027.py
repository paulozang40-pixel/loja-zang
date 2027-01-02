"""Acrescenta ao catálogo do site a Agenda do Pastor 2027 (semanal, 312 páginas).

Uso: python3 scripts/adicionar_agenda_do_pastor_2027.py <pasta das imagens> <peso kg> <altura cm>
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from build_catalog import save_image, ROOT

src, peso, alt = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
out_dir = os.path.join(ROOT, 'public', 'img', 'p')
cat_path = os.path.join(ROOT, 'src', 'data', 'produtos.json')
data = json.load(open(cat_path, encoding='utf-8'))
cache = {}
slug = 'agenda-do-pastor-2027'
img = lambda f, n: save_image(f, src, out_dir, f'{slug}-{n}', cache)


def capa(arquivo, nome):
    # a galeria corta fotos altas embaixo: a capa vai quadrada, sem recorte da borda branca
    r = img(arquivo, nome)
    with Image.open(os.path.join(src, arquivo)) as im:
        for lado, chave in ((960, 'src'), (480, 'thumb')):
            im.convert('RGB').resize((lado, lado), Image.LANCZOS).save(os.path.join(ROOT, 'public', r[chave].lstrip('/')), quality=86)
    r.update(w=960, h=960)
    return r


agenda = {
    'slug': slug, 'nome': 'Agenda do Pastor 2027', 'categoria': 'agendas',
    'subtitulo': 'Com devocionais, anotações de esboços e planner ministerial',
    'descricao': [
        'Feita para a rotina do pastor: em um só lugar você cuida da sua vida com Deus, prepara as mensagens, acompanha as ovelhas e organiza a igreja. Cada semana de 2027 ocupa duas páginas abertas, com devocional, plano de leitura da Bíblia, compromissos, aniversariantes, visitas e Escala de Domingo.',
        'Depois de cada semana há duas páginas de Pregação de Domingo para o seu esboço, com tema, texto base, introdução, três tópicos e conclusão. São 53 devocionais e 106 páginas de esboços no ano.',
        'O Manual de Cerimônias, em letra grande, traz roteiros para Santa Ceia, batismo, casamento, apresentação de crianças, culto fúnebre, consagração e posse de obreiros, além de textos bíblicos para 24 ocasiões.',
        'Traz ainda fichas de visita, novos convertidos, membros afastados, departamentos, reuniões de liderança, controle financeiro mensal, calendários 2027 e 2028 e o artigo "10 mandamentos do Pastor Aprovado". Um presente certo para o Dia do Pastor, aniversário, posse ou consagração.',
    ],
    'ficha': [['Ano', '2027 (datada)'], ['Formato', 'A5 (14,8 × 21 cm)'], ['Páginas', '312, coloridas'],
              ['Semanas', '53, em duas páginas cada'], ['Encadernação', 'Wire-o dourado'], ['Fechamento', 'Elástico dourado'], ['Autor', 'Pr. Paulo Zang'],
              ['Textos bíblicos', 'Almeida Revista e Corrigida']],
    'novo': True, 'destaque': True,
    'variantes': [{'id': slug, 'nome': None, 'preco': 59.9, 'atacado': [], 'peso': peso,
                   'dims': {'altura': alt, 'largura': 17.0, 'comprimento': 23.0}, 'gtin': None,
                   'imagens': [capa('01_capa_agenda_do_pastor_2027.jpg', 'capa')]}],
    'extras': [img(f, f'interna-{n}') for n, f in enumerate([
        '02_semana_em_duas_paginas.jpg', '03_53_devocionais.jpg', '04_pregacao_de_domingo.jpg', '05_manual_de_cerimonias.jpg',
        '06_cuidado_pastoral.jpg', '07_lideranca_e_escala.jpg', '08_calendarios_e_financas.jpg', '09_o_que_tem_dentro.jpg'])],
    'precoMin': 59.9, 'precoMax': 59.9,
}

prods = [p for p in data['produtos'] if p['slug'] != slug]
pos = min(i for i, p in enumerate(prods) if p['categoria'] == 'agendas')
prods[pos:pos] = [agenda]
data['produtos'] = prods
json.dump(data, open(cat_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(prods), 'produtos')
