# -*- coding: utf-8 -*-
"""Figuras 2 a 10 do Cap. 6: recortes de documentos oficiais (SEDUC/RO na 6.4.2; Bolsa Família na 6.3.1 e 6.4.1).

Recorta, por localização do texto, os trechos citados das Portarias SEDUC nº 1.861/2024
e nº 3.037/2022 e do caderno de Projeto de Vida do 3º ano, e marca em amarelo os
trechos discutidos (destaques da pesquisa, indicados na Fonte de cada figura).
Uso: python -I gerar_figuras_documentos.py <pasta_de_saida>
"""
import pymupdf, sys, os
from PIL import Image, ImageDraw
DPI = 220
sys.stdout.reconfigure(encoding='utf-8')
B = r'\\arquivo.AD.SEPOG.RO.GOV.BR\User_Profiles$\01271726297\Desktop\dissertação'
docs = {
 'p1861': B + r'\literatura\artigos citados\cap6-resultados\717648192-Portaria-0045823947-SEI-0045955185-Portaria-1861-1.pdf',
 'p3037': B + r'\literatura\artigos citados\cap6-resultados\Rondonia - 2022 - Portaria SEDUC 3037 matrizes curriculares do Novo Ensino Medio.pdf',
 'pv3': B + r'\Dados pesquisa\Referencial_Pedagogico_de_Projeto_de__Vida_3__ano_do_Ensino_Medio_FINAL_03.02.26.pdf',
}
def linhas(page):
    """[(y0, y1, x0, x1, texto)] por linha, na ordem de leitura."""
    out = []
    for b in page.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            t = ''.join(s['text'] for s in l['spans']).strip()
            if t:
                x0, y0, x1, y1 = l['bbox']; out.append((y0, y1, x0, x1, t))
    return sorted(out)

def y_de(page, termo, depois=0):
    for y0, y1, x0, x1, t in linhas(page):
        if termo.lower() in t.lower() and y0 >= depois:
            return y0, y1
    raise ValueError(f'não achei {termo!r}')

def recorte(doc, pg, ini, fim, nome, x=None, destaques=(), margem=6):
    page = pymupdf.open(docs[doc])[pg - 1]
    ya, _ = y_de(page, ini)
    _, yb = y_de(page, fim, ya)
    x0, x1 = x if x else (page.rect.x0 + 25, page.rect.x1 - 25)
    clip = pymupdf.Rect(x0, ya - margem, x1, yb + margem)
    pix = page.get_pixmap(dpi=DPI, clip=clip)
    img = Image.frombytes('RGB', (pix.width, pix.height), pix.samples)
    if destaques:
        cam = Image.new('RGBA', img.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(cam)
        k = DPI / 72
        for di, df in destaques:
            a, _ = y_de(page, di, ya); _, b = y_de(page, df, a)
            dr.rectangle([0, (a - clip.y0 - 2) * k, img.width, (b - clip.y0 + 2) * k], fill=(255, 214, 0, 70))
        img = Image.alpha_composite(img.convert('RGBA'), cam).convert('RGB')
    # moldura fina
    ImageDraw.Draw(img).rectangle([0, 0, img.width - 1, img.height - 1], outline=(150, 150, 150), width=2)
    caminho = os.path.join(OUT, nome); img.save(caminho, dpi=(DPI, DPI))
    print(nome, img.size, f'y {ya:.0f}-{yb:.0f}')

import sys, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
recorte('p1861', 3, 'VI- Plano de Ação', 'um Projeto de Vida;', 'fig_portaria1861_art3.png',
        destaques=[('VI- Plano de Ação', 'VI- Plano de Ação'), ('IX- Projeto de Vida', 'Projeto de Vida;')])
recorte('p1861', 12, 'V -Projeto de Vida', 'b) o simulado', 'fig_portaria1861_art26.png',
        destaques=[('a) consistirá', 'planejamento, resolutividade'), ('b) o simulado', 'b) o simulado')])
recorte('p3037', 22, 'ANEXO II', 'TOTAL GERAL', 'fig_portaria3037_matriz_integral.png', x=(201, 991),
        destaques=[('História', 'História'), ('Sociologia', 'Sociologia'), ('Filosofia', 'Filosofia'),
                   ('Projeto de Vida', 'Projeto de Vida'), ('Avaliação Semanal', 'Avaliação Semanal')])
recorte('pv3', 48, 'Projeto de vida para empreender', 'dicas para o desenvolvimento', 'fig_pv3_empreender.png', x=(45, 815), margem=22)
recorte('pv3', 99, '1. As suas oportunidades', 'de grande aplicação prática', 'fig_pv3_oportunidades.png', x=(70, 530),
        destaques=[('1. As suas oportunidades', '1. As suas oportunidades'), ('1.  Resposta pessoal', 'mente que nem todas'),
                   ('3 Resposta pessoal', 'condições financeiras para estudar')])
recorte('pv3', 105, 'Construindo os próprios caminhos', 'nenhum emprego.', 'fig_pv3_precarizacao.png', x=(55, 530),
        destaques=[('Porém, parece que', 'tecnologias disruptivas')])

# ---- Bolsa Família (seções 6.3.1 e 6.4.1): documentos oficiais da União
N = '//arquivo.AD.SEPOG.RO.GOV.BR/User_Profiles$/01271726297/Desktop/dissertação/literatura/normas-bolsa-familia/'
docs.update({
    'em2003': N + 'Brasil - 2003 - Exposicao de Motivos EM 47 C.CIVIL-PR MP 132 cria o Bolsa Familia.pdf',
    'emi2023': N + 'Brasil - 2023 - Exposicao de Motivos EMI 6 MDS MPO MF MP 1164 recria o Bolsa Familia.pdf',
    'p1058': N + 'Brasil - 2025 - Portaria MDS 1058 gestao de condicionalidades do Bolsa Familia.pdf',
})
recorte('p1058', 4, 'Art. 15. As famílias', '§ 1º A aplicação do alerta', 'fig_bf_portaria1058_efeitos.png', x=(70, 775),
        destaques=[('I - alerta', 'IV - cancelamento')])
recorte('em2003', 2, 'Para recebimento desses benefícios', 'famílias em suas capacidades', 'fig_bf_em2003_investimento.png', x=(75, 525), margem=17,
        destaques=[('facilitar a superação da pobreza', 'famílias em suas capacidades')])
recorte('emi2023', 4, 'A presente proposta de Medida', 'superarem vulnerabilidades', 'fig_bf_emi2023_capital_humano.png', x=(75, 525),
        destaques=[('Programa, reforçando', 'reprodução da pobreza.'), ('fundamental para o desenvolvimento', 'e adolescentes, visando')])
# a margem de 17 pt traz um resto da linha anterior no topo: retira-se
from PIL import Image, ImageDraw
_p = os.path.join(OUT, 'fig_bf_em2003_investimento.png'); _i = Image.open(_p)
_i = _i.crop((0, 30, _i.width, _i.height)); ImageDraw.Draw(_i).rectangle([0, 0, _i.width - 1, _i.height - 1], outline=(150, 150, 150), width=2)
_i.save(_p, dpi=(DPI, DPI))
