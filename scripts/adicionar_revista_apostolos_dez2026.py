"""Acrescenta ao catálogo do site (src/data/produtos.json) a revista de EBD
"Os Apóstolos de Cristo", com Revista do Aluno e Revista do Professor,
sem refazer o catálogo inteiro.

Uso: python3 scripts/adicionar_revista_apostolos_dez2026.py <pasta imagens aluno> <pasta imagens professor>
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_catalog import save_image, ROOT

aluno_dir, prof_dir = sys.argv[1:3]
out_dir = os.path.join(ROOT, 'public', 'img', 'p')
cat_path = os.path.join(ROOT, 'src', 'data', 'produtos.json')
data = json.load(open(cat_path, encoding='utf-8'))
cache = {}


def img(src_root, spec, name):
    return save_image(spec, src_root, out_dir, name, cache)


slug = 'revista-os-apostolos-de-cristo'
revista = {
    'slug': slug, 'nome': 'Os Apóstolos de Cristo – Revista de EBD', 'categoria': 'ebd',
    'subtitulo': 'Do chamado ao martírio: os Doze, Matias e Paulo na Bíblia e na história',
    'descricao': [
        'Revista para a Escola Bíblica com 13 lições, uma para cada apóstolo: Pedro, André, Tiago, João, Filipe, Bartolomeu, Tomé, Mateus, Tiago filho de Alfeu, Judas Tadeu, Simão o Zelote, Matias e Paulo.',
        'Cada lição mostra o chamado e o ministério do apóstolo nos Evangelhos e em Atos, o que os escritores cristãos antigos contam sobre a obra dele depois da Ascensão e a tradição sobre a sua morte, deixando claro o que é Bíblia, o que é história e o que é tradição.',
        'Revista do Aluno: o texto completo das 13 lições, com leitura bíblica, verdade prática, mapas e questionário (100 páginas).',
        'Revista do Professor: todo o texto do aluno, na mesma ordem, mais de 60 quadros de subsídio, quadros "Fonte histórica" com os trechos dos escritores antigos, mapas, panorama com linha do tempo da era apostólica e gabarito dos questionários (246 páginas).',
    ],
    'ficha': [['Lições', '13'], ['Formato', 'A5 (14,8 × 21 cm)'],
              ['Páginas', '100 (Aluno) e 246 (Professor)'], ['Miolo', 'Colorido'],
              ['Autor', 'Pr. Paulo Zang'], ['Textos bíblicos', 'Almeida Revista e Corrigida']],
    'novo': True, 'destaque': True,
    'variantes': [
        {'id': f'{slug}--aluno', 'nome': 'Revista do Aluno', 'preco': 19.2, 'atacado': [], 'peso': 0.2,
         'dims': {'altura': 2.0, 'largura': 16.0, 'comprimento': 23.0}, 'gtin': None,
         'imagens': [img(aluno_dir, '01_capa_revista_aluno_apostolos.jpg', f'{slug}-aluno-0')]},
        {'id': f'{slug}--professor', 'nome': 'Revista do Professor', 'preco': 34.5, 'atacado': [], 'peso': 0.4,
         'dims': {'altura': 3.0, 'largura': 16.0, 'comprimento': 23.0}, 'gtin': None,
         'imagens': [img(prof_dir, '01_capa_revista_professor_apostolos.jpg', f'{slug}-professor-0')]},
    ],
    'extras': [img(d, f, f'{slug}-extra-{n}') for n, (d, f) in enumerate([
        (aluno_dir, '03_kit_aluno_e_professor.jpg'),
        (aluno_dir, '11_interna_sumario_licao1.jpg'),
        (aluno_dir, '12_interna_pag_27_28.jpg'),
        (prof_dir, '11_interna_panorama_linha_tempo.jpg'),
        (prof_dir, '13_interna_mapas_quadros.jpg'),
        (prof_dir, '14_interna_fontes_licao1.jpg'),
        (prof_dir, '12_interna_gabarito_pag_47_48.jpg'),
    ])],
}
revista['precoMin'] = min(v['preco'] for v in revista['variantes'])
revista['precoMax'] = max(v['preco'] for v in revista['variantes'])

prods = [p for p in data['produtos'] if p['slug'] != slug]
# entra logo depois da última revista de EBD
pos = max(i for i, p in enumerate(prods) if p['categoria'] == 'ebd') + 1
prods[pos:pos] = [revista]
data['produtos'] = prods
json.dump(data, open(cat_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(prods), 'produtos')
