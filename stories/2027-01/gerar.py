"""Stories de janeiro/2027: chamada do carrossel das 14h24 (às 15h22) e quadros das 9h (resposta às 12h).
Rodar de dentro de stories/2026-11-mes (usa jogo.py e mes.py de lá)."""
import os, json
src = open('mes.py').read().split("BN='BLACK")[0]
exec(src)
OUT = '/home/claude/posts-instagram/stories/2027-01/'
PLAN.clear()
FEED = '/home/claude/posts-instagram/2027-01-feed/artes/'

def chamada(date, cid, linha):
    im = Image.new('RGBA', (W, H), PR + (255,)); d = ImageDraw.Draw(im)
    capa.tracked(d, (M, 210), 'POST NOVO NO PERFIL', fnt('mono500', 32), LM)
    cov = Image.open(FEED + f'{cid}_slide01.jpg').convert('RGB').resize((800, 1000))
    im.paste(cov, ((W - 800) // 2, 300))
    d.rounded_rectangle(((W - 800) // 2 - 4, 296, (W + 800) // 2 + 4, 1304), 18, outline=LM, width=4)
    capa.draw_title(d, segs(linha), M, 1380, fnt('pjs800', 58), 900, {'b': BR, 'd': LM}, 68)
    cta_emoji(im, d, 1560, 'Vai lá no perfil ver', '👆')
    handle(d); save(im, date, '1522', f'chamada-{cid}')

CH = {
 1: 'Esquece as 10 metas.\n*1 mudança por mês.*', 2: '15 dias de recesso.\n*O perfil não parou.*',
 3: '5 erros no WhatsApp\nque fazem o cliente *desistir.*', 4: 'Inventou a câmera digital\n*e quebrou por causa dela.*',
 5: 'Avaliação ruim no Google?\n*Copia este pedido.*', 6: '4 mitos que travam\n*a IA na sua empresa.*',
 7: 'Conheça o Grafite:\n*quem faz a arte.*', 8: 'Checklist do *Perfil\nda Empresa no Google.*',
 9: '3 coisas que a IA\n*não faz sozinha.*', 10: 'Mandou o preço e\n*o cliente sumiu?*',
 11: 'O celular que todo mundo\nteve. *Vendido em 2013.*', 12: 'Áudio de 5 minutos\n*vira lista de tarefas.*',
 13: 'A sua bio diz o que\nvocê faz? *Antes e depois.*', 14: 'Conheça o Olho Vivo:\n*ninguém publica sem ele.*',
 15: 'Antes de contratar\numa agência, *pergunte isso.*', 16: 'O erro número 1 no\n*Instagram de empresa.*',
 17: 'Reels com o celular\n*em 15 minutos.*', 18: 'Deixou a Amazon vender\n*por ela na internet.*',
 19: 'Proposta que demora\n*esfria o cliente.*', 20: '4 mitos sobre o\n*Instagram da sua empresa.*',
 21: 'Conheça o Replay:\n*a venda que não fechou.*', 22: 'O seu Instagram *vende*\nou só *existe?*',
 23: 'Se eu abrisse uma empresa\nhoje, *faria isso primeiro.*', 24: 'Pediu desconto?\n*Não precisa baixar o preço.*',
 25: 'Recusou US$ 44,6 bilhões.\n*Vendida por US$ 4,48 bi.*', 26: 'O cliente sumiu?\n*A IA acha onde esfriou.*',
 27: '"Quanto custa?"\n*Como você responde?*', 28: 'Shine e Shadow:\n*pra sua empresa ser achada.*',
 29: 'Checklist pra ser\n*indicado pelo ChatGPT.*', 30: 'Antes de postar,\n*eu faço 3 perguntas.*',
 31: 'Como pedir avaliação\n*sem ser chato.*',
}
for dia, linha in CH.items():
    chamada(f'2027-01-{dia:02d}', f'j{dia:02d}', linha)

D = lambda n: f'2027-01-{n:02d}'
# sexta 01: Ano Novo
T_heart(D(1), '0900', 'coracao', 'Toca no coração se\n2027 começou com\n*a família por perto.*')
T_text(D(2), '0900', 'embaralhada', 'SÁBADO: DESEMBARALHA', '*TÂNCIACONS*', 'É o que mais faz diferença\nno Instagram de empresa.\n\nAcertou? Me manda a palavra.', cta='Toca pra ver a resposta', em='👉', tam=110)
T_text(D(2), '1200', 'embaralhada-resposta', 'RESPOSTA', '*CONSTÂNCIA.*', 'Um post bom por dia\nganha de dez num dia só.\n\nQuem acertou de primeira?', tam=110)
T_ab(D(3), '0900', 'isso-aquilo', 'Cliente seu prefere...', 'Áudio no WhatsApp', 'Mensagem escrita')
T_emojis(D(4), '0900', '3-emojis', 'SEGUNDA: EMOJI', 'Como está a sua\nempresa na *1ª\nsegunda do ano?*', [('🚀', 'A todo vapor', None), ('🐢', 'Pegando no tranco', None), ('🏖️', 'Ainda de férias', None)])
T_long(D(5), '0900', 'mini-aula', 'Avaliação\nruim *também\nvende.*', 'Quem lê a avaliação ruim\nlê a sua resposta também.\n\nResponde com calma,\nsem brigar, e oferece\num caminho.\n\n*Quem lê vê que tem\ngente cuidando.*')
T_quiz(D(6), '0900', 'quiz', 'Pra começar a usar IA na empresa, *o que precisa?*', 'Um sistema caro e um técnico', 'Uma tarefa repetida e 10 minutos', 'B', 'Começa por uma tarefa\nque você repete toda semana.\n\n*O resto vem depois.*')
T_frase(D(7), '0900', 'complete', 'A tarefa que eu\nmais queria tirar\nda minha mesa é...')
T_heart(D(8), '0900', 'coracao', 'Toca no coração se\no seu cliente já te\n*achou pelo Google.*')
T_text(D(9), '0900', 'adivinha', 'SÁBADO: ADIVINHA', 'Quantos carrosséis\neu deixei prontos\n*pra janeiro?*', 'Me responde com um número.', cta='Chuta e toca pra ver', em='👉', tam=78)
T_text(D(9), '1200', 'adivinha-resposta', 'RESPOSTA', '*31.*', 'Um por dia,\nagendado em dezembro.\n\nQuem chegou mais perto?', tam=130)
T_ab(D(10), '0900', 'isso-aquilo', 'Cliente pediu o preço.\nVocê manda...', 'Só o valor', 'O valor e o que está incluído')
T_emojis(D(11), '0900', '3-emojis', 'SEGUNDA: EMOJI', 'Qual foi o seu\n*1º celular?*', [('📱', 'Nokia', None), ('📞', 'Motorola', None), ('🤳', 'Já foi smartphone', None)])
T_long(D(12), '0900', 'mini-aula', 'Áudio\nlongo\n*vira lista.*', 'Cliente mandou áudio\nde 5 minutos?\n\nCola a transcrição na IA\ne pede: "faz uma lista\ndo que ele pediu".\n\n*Você responde em 1 minuto.*')
T_quiz(D(13), '0900', 'quiz', 'O que a bio da empresa *precisa dizer primeiro?*', 'O que ela faz e pra quem', 'Há quantos anos ela existe', 'A', 'Quem chega no perfil\ndecide em segundos.\n\n*Primeiro o que você faz.\nDepois a história.*')
T_frase(D(14), '0900', 'complete', 'O erro que eu\nmais vejo nos posts\nde empresa é...')
T_heart(D(15), '0900', 'coracao', 'Toca no coração se\nvocê já se arrependeu\n*de contratar alguém.*')
T_text(D(16), '0900', 'embaralhada', 'SÁBADO: DESEMBARALHA', '*MIRSU*', 'É o erro número 1\nno Instagram de empresa.\n\nAcertou? Me manda a palavra.', cta='Toca pra ver a resposta', em='👉', tam=130)
T_text(D(16), '1200', 'embaralhada-resposta', 'RESPOSTA', '*SUMIR.*', 'Quem some do feed\nsome da lembrança\ndo cliente.\n\nQuem acertou?', tam=130)
T_ab(D(17), '0900', 'isso-aquilo', 'Gravar Reels\npra você é...', 'Tranquilo', 'Um sofrimento')
T_emojis(D(18), '0900', '3-emojis', 'SEGUNDA: EMOJI', 'Quanto da sua venda\nvem da *internet?*', [('🌐', 'Quase tudo', None), ('⚖️', 'Metade', None), ('🏪', 'Quase nada', None)])
T_long(D(19), '0900', 'mini-aula', 'Proposta\nrápida\n*vende mais.*', 'O cliente pediu orçamento\nporque quer resolver agora.\n\nMonta uma base pronta\ne ajusta pra cada um.\n\n*Manda no mesmo dia.*')
T_quiz(D(20), '0900', 'quiz', 'O que importa mais no *Instagram da empresa?*', 'Ter muitos seguidores', 'Ser seguido pelo cliente certo', 'B', 'Seguidor não paga boleto.\n\n*Cliente certo, sim.*')
T_frase(D(21), '0900', 'complete', 'A última venda que\neu perdi foi\nporque...')
T_heart(D(22), '0900', 'coracao', 'Toca no coração se\no seu Instagram\n*já te trouxe cliente.*')
T_text(D(23), '0900', 'adivinha', 'SÁBADO: ADIVINHA', 'Qual a 1ª coisa\nque eu faria numa\n*empresa nova?*', 'Me responde o seu palpite.', cta='Chuta e toca pra ver', em='👉', tam=78)
T_text(D(23), '1200', 'adivinha-resposta', 'RESPOSTA', 'Perfil no\n*Google.*', 'É de graça e é onde\no cliente procura primeiro.\n\nO resto tá no post\nde hoje às 14h.', tam=110)
T_ab(D(24), '0900', 'isso-aquilo', 'Cliente pediu desconto.\nVocê...', 'Baixa o preço', 'Mostra o que está incluído')
T_emojis(D(25), '0900', '3-emojis', 'SEGUNDA: EMOJI', 'Você já usou\no *Yahoo?*', [('👴', 'Muito', None), ('🤏', 'Um pouco', None), ('🤷', 'Nunca', None)])
T_long(D(26), '0900', 'mini-aula', 'Visualizou\ne *não\nrespondeu?*', 'Ele ainda está decidindo.\n\nVolta em 2 dias com\numa pergunta simples:\n"Ficou alguma dúvida?"\n\n*Sem pressão, sem sumir.*')
T_quiz(D(27), '0900', 'quiz', 'Quem pergunta "quanto custa?" *está...*', 'Pensando em comprar', 'Só curioso', 'A', 'É a pergunta de\nquem já se imaginou\ncomprando.\n\n*Responde com valor\ne próximo passo.*')
T_frase(D(28), '0900', 'complete', 'Quando alguém procura\no que eu vendo no\nGoogle, aparece...')
T_heart(D(29), '0900', 'coracao', 'Toca no coração se\nvocê já perguntou\n*pra IA qual empresa\ncontratar.*')
T_text(D(30), '0900', 'embaralhada', 'SÁBADO: DESEMBARALHA', '*DALIQUEDA*', 'É o que eu mais olho\nantes de postar.\n\nAcertou? Me manda a palavra.', cta='Toca pra ver a resposta', em='👉', tam=110)
T_text(D(30), '1200', 'embaralhada-resposta', 'RESPOSTA', '*QUALIDADE.*', 'Mas qualidade é\najudar quem lê,\nnão ficar bonito.\n\nQuem acertou?', tam=110)
T_ab(D(31), '0900', 'isso-aquilo', 'Em fevereiro\no seu Instagram vai...', 'Postar todo dia', 'Postar quando der')

json.dump(PLAN, open(OUT + 'plano.json', 'w'), ensure_ascii=False, indent=1)
print(len(PLAN))
