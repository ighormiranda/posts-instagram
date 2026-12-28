# -*- coding: utf-8 -*-
"""Estáticos das 20h07 de janeiro/2027 (@o.ighormiranda). 5 moldes, foto real sem blazer,
nenhuma foto repetida no mês. Uso: python3 estaticos.py [01 02 ...]"""
import os, sys, json
from gerar import *

OUTE = os.path.join(D, 'estaticos')

# (dia, frase, foto, oy, molde, linha da legenda, CTA)
E = [
 (1, '2027 não precisa de 10 metas.\n*Precisa de constância.*', 'estudio-branco-camisa-preta/sorrindo-bracos-cruzados.jpg', .1, 'faixa', 'Uma coisa por vez, toda semana, o ano inteiro.', 'Salva pra lembrar em março.'),
 (2, 'Quem descansa com sistema\n*volta na frente.*', 'reais-triagem/selfie-campo.jpg', .5, 'split', 'Férias de verdade são as que a empresa não para junto.', 'Manda pra quem ainda não tirou férias.'),
 (3, 'Cliente não some.\n*Ele esfria.*', 'estudio-branco-camisa-preta/caneca.jpg', .1, 'polaroid', 'E conversa fria esquenta de novo com a mensagem certa.', 'Comenta "esfriou" se já aconteceu com você.'),
 (4, 'Empresa grande também quebra\n*quando para de ouvir o cliente.*', 'reais-triagem/evento-camisa-rosa.jpg', .25, 'meia', 'Tamanho não protege ninguém de ficar pra trás.', 'Salva e lê de novo daqui a um ano.'),
 (5, 'Avaliação ruim bem respondida\n*também vende.*', 'estudio-branco-camisa-preta/serio-frente.jpg', .1, 'faixa', 'Quem lê a reclamação lê a sua resposta também.', 'Manda pra quem cuida do Google da empresa.'),
 (6, 'IA não substitui o dono.\n*Substitui a tarefa chata.*', 'estudio-camisa-roxa/apontando-cima.jpg', .1, 'split', 'Começa pela tarefa que você repete toda semana.', 'Comenta qual tarefa você tiraria da sua mesa.'),
 (7, 'Quem aparece todo dia\n*é lembrado primeiro.*', 'evento-a-vida-e-hoje/selfie-2.jpg', .2, 'polaroid', 'Não precisa ser perfeito. Precisa estar lá.', 'Salva pra segunda-feira.'),
 (8, 'O cliente te procura no Google\n*antes de te ligar.*', 'estudio-camiseta-roxa/1748.jpg', .1, 'meia', 'O que ele acha lá decide se a ligação acontece.', 'Pesquisa o nome da sua empresa agora e me conta o que apareceu.'),
 (9, 'Feito é melhor que perfeito.\n*Agendado é melhor que feito.*', 'club-med/ski-orelha.jpg', .5, 'faixa', 'O post agendado sai mesmo no dia em que você não pode.', 'Manda pra quem posta só quando sobra tempo.'),
 (10, 'Preço sem valor\n*vira pechincha.*', 'estudio-camisa-roxa/sorrindo.jpg', .1, 'tipo', 'Antes do número, mostra o que está incluído.', 'Salva pra próxima vez que alguém pedir o preço.'),
 (11, 'Toda empresa tem um iPhone chegando.\n*Qual é o seu?*', 'estudio-branco-camisa-preta/mao-no-queixo.jpg', .1, 'split', 'A mudança que vai mexer no seu mercado já começou em algum lugar.', 'Comenta qual é a do seu ramo.'),
 (12, 'Áudio de 5 minutos\n*vira lista de 5 linhas.*', 'reais-triagem/webcam-2.jpg', .2, 'polaroid', 'Cola a transcrição na IA e pede a lista do que o cliente pediu.', 'Salva e testa no próximo áudio longo.'),
 (13, 'A sua bio é\n*a primeira venda do dia.*', 'estudio-branco-camisa-preta/olhando-cima-celular.jpg', .1, 'meia', 'Diz o que você faz, pra quem, e o próximo passo.', 'Me manda a sua bio nos comentários que eu dou uma olhada.'),
 (14, 'Ninguém publica sem revisar.\n*Nem eu.*', 'estudio-camisa-roxa/dedo-na-testa.jpg', .1, 'faixa', 'Erro de digitação no post custa mais do que 2 minutos de revisão.', 'Manda pra quem posta direto, sem ler de novo.'),
 (15, 'Agência boa não é barata.\n*E agência barata sai cara.*', 'reais-triagem/evento-sentado-jaqueta.jpg', .2, 'split', 'Pergunta o que está incluído antes de comparar preço.', 'Salva pra próxima reunião com agência.'),
 (16, 'Quem some do feed\n*some da cabeça do cliente.*', 'evento-a-vida-e-hoje/apontando-baixo.jpg', .2, 'tipo', 'Constância ganha de post bonito uma vez por mês.', 'Comenta há quantos dias você não posta.'),
 (17, 'Vídeo bom\n*é o que foi postado.*', 'reais-triagem/selfie-rua-2.jpg', .25, 'polaroid', 'Celular, janela e 3 frases. O resto você aprende postando.', 'Salva e grava o seu hoje.'),
 (18, 'Quem não vende na internet\n*vende pra quem vende.*', 'estudio-moletom-verde/1744.jpg', .1, 'meia', 'Deixar outro ser a sua vitrine tem preço.', 'Manda pro seu sócio.'),
 (19, 'Proposta que demora\n*esfria o cliente.*', 'estudio-branco-camisa-preta/sentado-banco.jpg', .2, 'faixa', 'Monta uma base pronta e ajusta pra cada um. Manda no mesmo dia.', 'Salva pra próxima proposta.'),
 (20, 'Seguidor não paga boleto.\n*Cliente paga.*', 'reais-triagem/palco-premio.jpg', .15, 'split', 'Melhor 500 seguidores certos do que 50 mil que nunca compram.', 'Comenta se concorda.'),
 (21, 'Venda perdida tem motivo.\n*Descobre qual.*', 'estudio-camiseta-roxa/1751.jpg', .1, 'polaroid', 'Pergunta, com educação, por que ele não fechou. A resposta vale ouro.', 'Salva pra próxima venda que não fechar.'),
 (22, 'Perfil bonito\nnão é *perfil\nque vende.*', None, 0, 'tipo', 'Bonito chama atenção. Claro e constante vende.', 'Quer que a Liga arrume o seu? O link tá na bio.'),
 (23, 'Começar pequeno\n*ainda é começar.*', 'viagem/praca.jpg', .3, 'meia', 'Um post por semana já é mais do que nada.', 'Manda pra quem está esperando a hora certa.'),
 (24, 'Desconto sem motivo\n*ensina o cliente a pedir.*', 'estudio-moletom-makers/serio-1.jpg', .1, 'faixa', 'Se for dar desconto, troca por alguma coisa: prazo, volume ou pagamento à vista.', 'Salva pra próxima negociação.'),
 (25, 'Dizer não pra oferta certa\n*custa caro.*', 'estudio-branco-camisa-preta/sentado-maos.jpg', .15, 'split', 'Nem toda oportunidade volta. Às vezes ela vai pro concorrente.', 'Comenta se você já se arrependeu de um não.'),
 (26, 'Visualizou e não respondeu?\n*Ainda está decidindo.*', 'reais-triagem/webcam-3.jpg', .2, 'tipo', 'Volta em 2 dias com uma pergunta simples. Sem pressão.', 'Salva pra hoje à noite.'),
 (27, '"Quanto custa?"\n*é pergunta de quem quer comprar.*', 'estudio-camisa-roxa/apontando-lado.jpg', .1, 'polaroid', 'Responde com valor, o que está incluído e o próximo passo.', 'Manda pra quem atende o WhatsApp da empresa.'),
 (28, 'Ser achado\n*vale mais que ser bonito.*', 'estudio-moletom-makers/bracos-cruzados.jpg', .1, 'meia', 'Quem não aparece no Google não entra na conta do cliente.', 'Pesquisa o seu ramo e a sua cidade e me conta se você aparece.'),
 (29, 'Hoje o cliente pergunta pra IA\n*quem é o melhor.*', 'estudio-camiseta-roxa/1750.jpg', .1, 'faixa', 'E a IA responde com quem tem avaliação, site e presença.', 'Pergunta pro ChatGPT sobre o seu ramo e me conta o que ele disse.'),
 (30, 'Antes de postar, pergunta:\n*isso ajuda quem?*', 'estudio-camisa-roxa/serio.jpg', .12, 'split', 'Post que ajuda alguém é post que alguém salva.', 'Salva pra antes do próximo post.'),
 (31, 'Fim de mês é hora de\n*olhar o que funcionou.*', 'jantar/brinde-vinho.jpg', .3, 'polaroid', 'Vê os 3 posts que mais trouxeram conversa e faz mais deles.', 'Comenta qual foi o seu melhor post de janeiro.'),
]

DIAS = ['SEGUNDA', 'TERÇA', 'QUARTA', 'QUINTA', 'SEXTA', 'SÁBADO', 'DOMINGO']
import datetime

def handle(d, cor):
    d.text((M, H - 92), '@o.ighormiranda', font=f('mono500', 24), fill=cor)

def foto_box(path, w, h, oy):
    im = ImageOps.exif_transpose(Image.open(FOT + path)).convert('RGB')
    return ImageOps.fit(im, (w, h), centering=(0.5, oy))

def m_faixa(dia, fr, foto, oy):
    im = foto_cheia(foto, oy); im = gradiente(im, 640, PR, 250); d = ImageDraw.Draw(im)
    s = fit(d, fr, 'pjs800', 76, W - 2 * M, 300)
    y = H - 150 - len(wrap(d, fr, f('pjs800', s), W - 2 * M)) * int(s * 1.16)
    tracked(d, M, y - 60, DIAS[datetime.date(2027, 1, dia).weekday()], f('mono500', 26), LM)
    draw_rich(d, fr, M, y, s, 'pjs800', BR, LM); handle(d, (200, 200, 200)); return im

def m_split(dia, fr, foto, oy):
    im = Image.new('RGB', (W, H), PR); im.paste(foto_box(foto, W, 780, oy), (0, 0)); d = ImageDraw.Draw(im); d.rectangle((0, 780, W, 790), fill=LM)
    s = fit(d, fr, 'pjs800', 78, W - 2 * M, 380)
    draw_rich(d, fr, M, 860, s, 'pjs800', BR, LM)
    d.text((M, H - 92), '@o.ighormiranda', font=f('mono500', 24), fill=(150, 150, 150)); return im

def m_polaroid(dia, fr, foto, oy):
    im = Image.new('RGB', (W, H), CR); d = ImageDraw.Draw(im)
    s = fit(d, fr, 'pjs800', 74, W - 2 * M, 300)
    y = draw_rich(d, fr, M, 120, s, 'pjs800', PR, VD)
    card = Image.new('RGB', (640, 760), (255, 255, 255)); card.paste(foto_box(foto, 600, 640, oy), (20, 20))
    cd = ImageDraw.Draw(card); cd.text((24, 680), DIAS[datetime.date(2027, 1, dia).weekday()].lower() + ', ' + f'{dia:02d}/01', font=f('mono500', 26), fill=(110, 110, 110))
    card = card.rotate(-4, expand=True, fillcolor=CR, resample=Image.BICUBIC)
    sh = Image.new('RGB', card.size, (205, 198, 186))
    yy = max(y + 50, H - card.height - 80)
    im.paste(sh, (W - card.width - 40 + 12, yy + 12)); im.paste(card, (W - card.width - 40, yy))
    handle(ImageDraw.Draw(im), (120, 120, 115)); return im

def m_meia(dia, fr, foto, oy):
    im = Image.new('RGB', (W, H), VE); im.paste(foto_box(foto, 520, H, oy), (W - 520, 0)); d = ImageDraw.Draw(im)
    s = fit(d, fr, 'pjs800', 66, 470, 700)
    n = len(wrap(d, fr, f('pjs800', s), 470)); y = (H - n * int(s * 1.16)) // 2
    d.rectangle((M, y - 60, M + 80, y - 52), fill=LM)
    draw_rich(d, fr, M, y, s, 'pjs800', BR, LM, maxw=470); handle(d, (150, 190, 160)); return im

def m_tipo(dia, fr, foto, oy):
    im = Image.new('RGB', (W, H), PR); d = ImageDraw.Draw(im)
    s = fit(d, fr, 'pjs800', 104, W - 2 * M, 700)
    n = len(wrap(d, fr, f('pjs800', s), W - 2 * M)); y = (H - n * int(s * 1.16)) // 2 - 60
    if foto:
        c = foto_box(foto, 220, 220, oy); mk = Image.new('L', (220, 220), 0); ImageDraw.Draw(mk).ellipse((0, 0, 219, 219), fill=255)
        d.ellipse((M - 6, H - 380 - 6, M + 226, H - 380 + 226), fill=LM); im.paste(c, (M, H - 380), mk)
    else:
        tracked(d, M, 150, 'O.IGHORMIRANDA', f('mono500', 26), LM)
    draw_rich(d, fr, M, y, s, 'pjs800', BR, LM); handle(d, (150, 150, 150)); return im

MOL = dict(faixa=m_faixa, split=m_split, polaroid=m_polaroid, meia=m_meia, tipo=m_tipo)

if __name__ == '__main__':
    os.makedirs(OUTE, exist_ok=True); alvo = sys.argv[1:]; plano = []
    for dia, fr, foto, oy, mol, l1, cta in E:
        leg = f"@o.ighormiranda\n{fr.replace('*', '').replace(chr(10), ' ')}\n{l1}\n{cta}"
        fn = f'e{dia:02d}.jpg'
        plano.append(dict(id=f'e{dia:02d}', data=f'2027-01-{dia:02d} 20:07:00', molde=mol, foto=foto, arquivo=fn, legenda=leg))
        if not alvo or f'{dia:02d}' in alvo:
            MOL[mol](dia, fr, foto, oy).save(os.path.join(OUTE, fn), quality=90)
    json.dump(plano, open(os.path.join(D, 'plano-estaticos.json'), 'w'), ensure_ascii=False, indent=1)
    fotos = [x[2] for x in E if x[2]]; assert len(fotos) == len(set(fotos)), 'foto repetida'
    print(len(plano))
