# -*- coding: utf-8 -*-
"""Carrosseis de janeiro/2027 do @o.ighormiranda. Um por dia, 14h24 (BRT).
Moldes: N ano novo, G historia com foto real, J erros, A caso arquivado,
B pedido pronto pra IA, D mito x verdade, E antes e depois, F superagentes,
C checklist, I conversa, K passo a passo."""

SEGUE = "Segue @o.ighormiranda pra mais."

POSTS = [
# ---------------------------------------------------------------- 01 sex
dict(id="j01", dia=1, molde="N",
 slides=[
  dict(t="capa", chapeu="Feliz 2027", titulo="Esquece as 10 metas.\n*1 mudança por mês.*", sub="12 passos pequenos pra sua empresa. Salva e volta aqui todo mês."),
  dict(t="texto", titulo="Meta grande assusta e *some em fevereiro.*", sub="Passo pequeno, feito todo mês, vira costume. E costume muda empresa."),
  dict(t="grade", titulo="Salva: *1 por mês*", meses=[
    ("JAN","Anote de onde veio cada cliente novo."),
    ("FEV","Peça avaliação no Google pra quem comprou."),
    ("MAR","Arrume a bio: o que você faz e pra quem."),
    ("ABR","Responda todo contato no mesmo dia."),
    ("MAI","Grave 1 vídeo por semana."),
    ("JUN","Revise seus preços e custos."),
    ("JUL","Deixe prontas as respostas das 5 perguntas mais comuns."),
    ("AGO","Teste uma IA numa tarefa que você repete."),
    ("SET","Chame 10 clientes antigos pra conversar."),
    ("OUT","Troque as fotos do Google e do site."),
    ("NOV","Planeje o fim de ano com antecedência."),
    ("DEZ","Olhe o ano e escolha o que repetir.")]),
  dict(t="texto", chapeu="Janeiro, na prática", titulo="Pergunte a todo cliente novo: *como você me conheceu?*", sub="Anote numa planilha simples. Em 30 dias você sabe onde vale gastar tempo e dinheiro."),
  dict(t="final", titulo="Começa hoje *pelo mês 1.*", sub="Salva este post e volta aqui todo começo de mês."),
 ],
 legenda="""@o.ighormiranda
Feliz 2027. Em vez de 10 metas que somem em fevereiro, 1 mudança pequena por mês na sua empresa.

Salva o post e volta aqui todo começo de mês. Qual dos 12 você começa primeiro? Me conta aqui."""),

# ---------------------------------------------------------------- 02 sab
dict(id="j02", dia=2, molde="G", foto="club-med/ski-club-med.jpg",
 slides=[
  dict(t="capa", chapeu="De volta", titulo="15 dias de recesso.\nO perfil *não parou um dia.*"),
  dict(t="texto", titulo="Não foi sorte.\nNem funcionário trabalhando *no feriado.*"),
  dict(t="texto", titulo="Antes de sair, deixei a quinzena *pronta e agendada:*", sub="posts, legendas e horários."),
  dict(t="texto", titulo="E todo dia um superagente de IA achava a notícia do dia e montava o post.", sub="Eu só aprovava pelo celular."),
  dict(t="lista", titulo="Dá pra começar *sem IA:*", itens=["Escolha 3 horários fixos.","Produza a semana inteira num dia só.","Agende tudo de uma vez."]),
  dict(t="final", titulo="Sua empresa pode descansar *sem sumir.*", sub="Segue pra ver como isso funciona por dentro."),
 ],
 legenda="""@o.ighormiranda
Voltei do recesso. Foram 15 dias fora, e o perfil postou todo dia.

Não precisa de IA pra começar: 3 horários fixos, a semana produzida num dia só e tudo agendado de uma vez.

Segue que eu mostro como funciona por dentro."""),

# ---------------------------------------------------------------- 03 dom
dict(id="j03", dia=3, molde="J",
 slides=[
  dict(t="capa", titulo="5 erros que fazem o cliente *desistir* no seu WhatsApp"),
  dict(t="erro", k=1, titulo="Demorar horas pra responder.", corpo="Quem pergunta pra você está perguntando pro concorrente também."),
  dict(t="erro", k=2, titulo="Mandar áudio de 3 minutos.", corpo="Muita gente não pode ouvir na hora. Escreva o principal."),
  dict(t="erro", k=3, titulo="Fugir do preço.", corpo="\"Depende\" sem explicação parece que você esconde. Dê uma faixa ou diga do que depende."),
  dict(t="erro", k=4, titulo="Não dizer o próximo passo.", corpo="Termine com uma pergunta fácil: \"Posso reservar pra quinta?\""),
  dict(t="erro", k=5, titulo="Sumir depois do orçamento.", corpo="Volte em 2 dias com uma mensagem curta. Muita venda se perde por esquecimento."),
  dict(t="final", titulo="Qual desses você *mais vê* por aí?", sub="Me conta aqui nos comentários."),
 ],
 legenda="""@o.ighormiranda
5 erros que fazem o cliente desistir no WhatsApp da sua empresa. O 5º é o mais comum.

Manda pra quem atende o WhatsApp aí. E me conta: qual desses você mais vê?"""),

# ---------------------------------------------------------------- 04 seg
dict(id="j04", dia=4, molde="A", caso="02", empresa="KODAK",
 slides=[
  dict(t="capa", gancho="Ela inventou a câmera digital.\n*E quebrou por causa dela.*"),
  dict(t="ficha", ficha=[("caso nº","02"),("setor","filme fotográfico"),("ano","1975"),("local","Rochester, EUA")], texto="Em 1975, um engenheiro da Kodak, Steve Sasson, montou a *primeira câmera digital.*"),
  dict(t="texto", texto="Os chefes viram a câmera funcionando.\n\nE disseram que *não viam mercado* pra ela.", sub="A Kodak vivia de vender filme. Câmera sem filme não combinava com o negócio dela."),
  dict(t="ano", ano="2012", texto="Em janeiro de 2012, a Kodak pediu recuperação judicial nos EUA.\n\nA câmera digital tinha tomado o lugar do filme."),
  dict(t="licao", antes="O erro não foi falta de ideia.", texto="Foi proteger o produto de hoje *e perder o cliente de amanhã.*"),
  dict(t="salva", titulo="2 perguntas pra fazer hoje:", itens=["O que eu vendo hoje que a IA pode deixar mais barato ou desnecessário?","Se eu não fizer isso, quem vai fazer?"]),
  dict(t="final", texto="Toda segunda tem *caso novo.*", sub="Qual empresa você acha que vira o próximo caso? Me conta."),
 ],
 legenda="""@o.ighormiranda
Caso Arquivado 02: a Kodak inventou a câmera digital em 1975. Em 2012, pediu recuperação judicial.

O erro não foi falta de ideia. Foi proteger o produto de hoje e perder o cliente de amanhã.

Salva a tela 6 e responde as 2 perguntas sobre a sua empresa. Toda segunda tem caso novo.

Fontes: IEEE Spectrum (história da primeira câmera digital, de Steve Sasson) e IPWatchdog (01/11/2014)."""),

# ---------------------------------------------------------------- 05 ter
dict(id="j05", dia=5, molde="B",
 slides=[
  dict(t="capa", titulo="Recebeu avaliação ruim no Google?\n*Copia este pedido pra IA.*", sub="Funciona no ChatGPT, no Claude ou no Gemini.", bolha="Um cliente deixou 1 estrela. Me ajuda a responder?"),
  dict(t="texto", titulo="Avaliação ruim respondida com raiva espanta *mais cliente* que a própria avaliação."),
  dict(t="prompt", titulo="Copia e cola:", prompt="Você é o dono de [tipo de empresa]. Um cliente deixou esta avaliação no Google: [cole a avaliação].\n\nEscreva uma resposta curta e educada, sem desculpa genérica. Reconheça o problema, diga o que vamos fazer e convide a pessoa a falar com a gente pelo [canal]. No máximo 4 frases."),
  dict(t="lista", titulo="Antes de publicar, *confira:*", itens=["Não promete o que você não pode cumprir.","Não expõe dado do cliente.","Tem o seu jeito de falar."]),
  dict(t="texto", titulo="Quem lê a resposta não é só quem reclamou.\n*É o próximo cliente.*"),
  dict(t="final", titulo="Salva pra usar *na próxima.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Avaliação ruim no Google: copia o pedido da tela 3, cola no ChatGPT, no Claude ou no Gemini e troca o que está entre colchetes.

Antes de publicar, confere as 3 coisas da tela 4. Quem lê a resposta é o seu próximo cliente.

Salva pra usar na próxima."""),

# ---------------------------------------------------------------- 06 qua
dict(id="j06", dia=6, molde="D",
 slides=[
  dict(t="capa", titulo="4 mitos que impedem a sua empresa *de usar IA*"),
  dict(t="mito", mito="IA é coisa de empresa grande.", verdade="Tem versão grátis. Dá pra começar com uma tarefa só."),
  dict(t="mito", mito="Preciso saber programar.", verdade="Você escreve o pedido em português, como numa mensagem."),
  dict(t="mito", mito="A IA vai falar besteira pro meu cliente.", verdade="Comece usando por trás: rascunho, resumo, lista. Você revisa antes de sair."),
  dict(t="mito", mito="Vou perder o jeito da minha empresa.", verdade="Mande exemplos de textos seus e peça pra ela escrever no seu jeito."),
  dict(t="texto", chapeu="Por onde começar", titulo="Escolha a tarefa que você *mais repete* na semana.", sub="É ali que a IA devolve tempo primeiro."),
  dict(t="final", titulo="Qual mito você *já ouviu* por aí?", sub="Me conta nos comentários."),
 ],
 legenda="""@o.ighormiranda
4 mitos que ainda seguram muita empresa longe da IA.

Por onde começar: a tarefa que você mais repete na semana.

Manda pra aquele amigo empresário que diz que IA "não é pra ele"."""),

# ---------------------------------------------------------------- 07 qui
dict(id="j07", dia=7, molde="F", heroi="Grafite", arte="Grafite - LP 9x16 (OFICIAL).png",
 slides=[
  dict(t="capa", chapeu="Conheça os superagentes", titulo="Grafite:\n*quem faz a arte.*"),
  dict(t="explica"),
  dict(t="texto", titulo="O Grafite monta carrossel, capa e Reels *na identidade de cada cliente.*"),
  dict(t="texto", titulo="A regra nº 1 dele: *nunca a mesma cara.*", sub="Cada post tem que parecer pensado pra ocasião, não um modelo repetido."),
  dict(t="lista", titulo="Copie a regra dele *hoje:*", itens=["Uma cor de destaque só.","Texto grande, que dá pra ler no celular.","Uma ideia por tela."]),
  dict(t="final", titulo="O superagente faz o trabalho pesado.\n*Quem decide sou eu.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Este é o Grafite, o superagente que faz as artes aqui na Liga. Os superagentes são personagens: cada um representa uma etapa do trabalho, com IA, regra e gente revisando.

Copia as 3 regras da tela 5 no próximo post da sua empresa. Segue pra conhecer os outros."""),

# ---------------------------------------------------------------- 08 sex
dict(id="j08", dia=8, molde="C",
 slides=[
  dict(t="capa", titulo="Checklist do *Perfil da Empresa no Google*", sub="Salva e confere hoje. Leva 15 minutos."),
  dict(t="check", chapeu="O básico", itens=["Categoria principal certa.","Horário atualizado, com feriados.","Telefone e site funcionando."]),
  dict(t="check", chapeu="O que o cliente vê", itens=["Fotos recentes da fachada, do lugar e da equipe.","Produtos ou serviços cadastrados, com descrição.","Uma postagem nova por semana."]),
  dict(t="check", chapeu="O que traz cliente", itens=["Toda avaliação respondida, boa ou ruim.","Pedido de avaliação depois de cada atendimento.","Descrição dizendo o que você faz e onde."]),
  dict(t="final", titulo="Quantos você *marcou?*", sub="Comenta o número. Menos de 6, já sabe o que fazer esta semana."),
 ],
 legenda="""@o.ighormiranda
Checklist do Perfil da Empresa no Google: 9 itens, 15 minutos.

É ali que muito cliente decide se liga pra você ou pro vizinho. Salva e comenta quantos você marcou."""),

# ---------------------------------------------------------------- 09 sab
dict(id="j09", dia=9, molde="G", foto="jaqueta-externa/bracos-cruzados.jpg",
 slides=[
  dict(t="capa", chapeu="Regra minha", titulo="Uso IA o dia todo.\n*Mas 3 coisas ela não faz sozinha.*"),
  dict(t="num", k=1, titulo="Decidir preço.", sub="A IA monta os cenários. Quem conhece o custo e o cliente sou eu."),
  dict(t="num", k=2, titulo="Publicar sem revisão.", sub="Todo post é conferido antes de sair. Número sem fonte não sai."),
  dict(t="num", k=3, titulo="Responder cliente chateado.", sub="Ela pode sugerir o texto. Quem lê e manda sou eu."),
  dict(t="texto", titulo="A IA faz o trabalho pesado.\n*A decisão continua sendo do dono.*"),
  dict(t="final", titulo="E você, o que *não deixa* a IA fazer?", sub="Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
Eu uso IA o dia todo na Liga. Mas 3 coisas ela não faz sozinha: decidir preço, publicar sem revisão e responder cliente chateado.

E você, o que não deixa a IA fazer? Me conta aqui."""),

# ---------------------------------------------------------------- 10 dom
dict(id="j10", dia=10, molde="I",
 slides=[
  dict(t="capa", titulo="Mandou o preço e *o cliente sumiu?*", chat=[("c","Oi! Quanto fica?"),("e","Fica R$ 890.")], rodape="visto às 14:02"),
  dict(t="texto", titulo="Sumiço nem sempre é \"não\".", sub="Muita gente só se distraiu, ficou com dúvida ou foi comparar."),
  dict(t="chat", titulo="Mensagem que reabre *sem pressionar:*", chat=[("e","Oi, Carla! Fiquei pensando no que você me contou sobre a dor nas costas. Se ajudar, consigo dividir em 2 vezes. Quer que eu reserve o horário de quinta?")]),
  dict(t="lista", titulo="Por que *funciona:*", itens=["Lembra o problema dela, não o seu preço.","Tira uma dúvida comum: o valor.","Dá um próximo passo fácil."]),
  dict(t="chat", titulo="O que *não* mandar:", chat=[("e","E aí, vai fechar?"),("e","Ainda tem interesse?")], riscado=True, sub="Soa como cobrança. O cliente some de vez."),
  dict(t="final", titulo="Salva pra usar *no próximo sumiço.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Mandou o preço e o cliente sumiu? A mensagem da tela 3 reabre a conversa sem pressionar.

Troca o nome, o problema e a condição pelos seus. Exemplo criado para este post.

Salva pra usar no próximo sumiço."""),

# ---------------------------------------------------------------- 11 seg
dict(id="j11", dia=11, molde="A", caso="03", empresa="NOKIA",
 slides=[
  dict(t="capa", gancho="O celular que todo mundo teve.\n*Vendido em 2013.*"),
  dict(t="ficha", ficha=[("caso nº","03"),("setor","celulares"),("ano","2007"),("local","Espoo, Finlândia")], texto="Por muitos anos, pra muita gente, ter celular *era ter um Nokia.*"),
  dict(t="texto", texto="Em 2007, a Apple lançou o iPhone.\n\nTela de toque, internet e *aplicativos.*", sub="O celular deixou de ser só pra ligar."),
  dict(t="texto", texto="A Nokia demorou a mudar o jeito de fazer celular.", sub="Enquanto isso, o cliente mudou o jeito de usar."),
  dict(t="ano", ano="2013", texto="Em setembro de 2013, a Nokia vendeu a divisão de celulares para a Microsoft."),
  dict(t="licao", antes="O cliente não compra o produto.", texto="Compra o que o produto faz por ele. *Quando isso muda, o produto tem que mudar junto.*"),
  dict(t="salva", titulo="2 perguntas pra fazer hoje:", itens=["O que o meu cliente já resolve pelo celular que antes resolvia comigo pessoalmente?","Ele consegue resolver isso com a minha empresa?"]),
  dict(t="final", texto="Toda segunda tem *caso novo.*", sub="Você teve um Nokia? Qual? Me conta."),
 ],
 legenda="""@o.ighormiranda
Caso Arquivado 03: a Nokia. Por anos, ter celular era ter um Nokia. Em 2007 veio o iPhone. Em 2013, a Nokia vendeu a divisão de celulares para a Microsoft.

O cliente não compra o produto. Compra o que ele faz por ele.

Salva a tela 7. E me conta: qual Nokia você teve?

Fonte: Microsoft, comunicado de 03/09/2013 sobre a compra da divisão de aparelhos da Nokia."""),

# ---------------------------------------------------------------- 12 ter
dict(id="j12", dia=12, molde="B",
 slides=[
  dict(t="capa", titulo="Cliente mandou áudio de 5 minutos?\n*A IA transforma em lista de tarefas.*", sub="Funciona no ChatGPT, no Claude ou no Gemini.", bolha="Áudio · 5:12"),
  dict(t="texto", chapeu="Passo 1", titulo="Pegue o texto do áudio.", sub="Muitos celulares já mostram a transcrição no próprio WhatsApp. Se o seu não mostra, ouça e cole os pontos principais."),
  dict(t="prompt", titulo="Passo 2: copia e cola", prompt="Abaixo está o que um cliente me pediu. Organize em uma lista de tarefas, com prazo quando ele disser, e separe o que ainda preciso perguntar pra ele.\n\nTexto: [cole aqui]"),
  dict(t="prompt", titulo="Passo 3: feche o combinado", prompt="Agora escreva uma mensagem curta pro cliente confirmando o que eu entendi, em tópicos, terminando com: \"É isso mesmo?\""),
  dict(t="texto", titulo="Cliente que recebe \"entendi assim, confere?\" *confia mais.*", sub="E você não esquece nada do que ele pediu."),
  dict(t="final", titulo="Salva pro próximo *áudio longo.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Cliente mandou áudio de 5 minutos? Copia os pedidos das telas 3 e 4 e a IA transforma o áudio em lista de tarefas e numa mensagem de confirmação.

Salva pro próximo áudio longo."""),

# ---------------------------------------------------------------- 13 qua
dict(id="j13", dia=13, molde="E",
 slides=[
  dict(t="capa", titulo="A sua bio diz o que você faz?\n*3 antes e depois.*"),
  dict(t="texto", titulo="Quem cai no seu perfil decide *em segundos* se segue ou vai embora.", sub="A bio é a primeira coisa que essa pessoa lê."),
  dict(t="ad", chapeu="Exemplo 1 · clínica", antes="Cuidando de você com amor. Agende já!", depois="Fisioterapia para dor nas costas em Niterói. Primeira consulta em até 48 h. Agende pelo link."),
  dict(t="ad", chapeu="Exemplo 2 · loja", antes="Moda, estilo e atitude.", depois="Roupa feminina do 36 ao 54. Entrega em todo o Rio. Novidade toda terça."),
  dict(t="ad", chapeu="Exemplo 3 · restaurante", antes="O melhor sabor da cidade.", depois="Comida caseira por quilo no Centro. Seg a sáb, 11h às 15h. Cardápio do dia nos destaques."),
  dict(t="lista", titulo="Fórmula pra *copiar:*", itens=["O que você faz.","Pra quem ou onde.","Por que escolher você.","O que fazer agora."]),
  dict(t="final", titulo="Arruma a sua *hoje.*", sub="Exemplos criados para este post. "+SEGUE),
 ],
 legenda="""@o.ighormiranda
3 bios antes e depois. A de antes é bonita. A de depois diz o que a empresa faz, pra quem e o que fazer agora.

Fórmula na tela 6. Exemplos criados para este post.

Manda pra quem cuida do Instagram da sua empresa."""),

# ---------------------------------------------------------------- 14 qui
dict(id="j14", dia=14, molde="F", heroi="Olho Vivo", arte="Olho Vivo - LP 9x16 (OFICIAL).png",
 slides=[
  dict(t="capa", chapeu="Conheça os superagentes", titulo="Olho Vivo:\n*ninguém publica sem ele.*"),
  dict(t="explica"),
  dict(t="texto", titulo="O Olho Vivo confere texto, foto, número e fonte *antes de qualquer post sair.*"),
  dict(t="texto", titulo="Tem número no post?\nEle pergunta: *de onde veio?*", sub="Sem fonte, não sai."),
  dict(t="check", chapeu="Checklist dele pra você usar", itens=["Nome do cliente escrito certo?","Número com fonte?","Link funcionando?","Foto com permissão?","Data e horário certos?"]),
  dict(t="final", titulo="Um erro publicado custa mais *que 5 minutos de conferência.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Este é o Olho Vivo, o superagente que confere tudo antes de publicar. Os superagentes são personagens: cada um representa uma etapa do trabalho aqui na Liga.

O checklist dele está na tela 5. Salva e usa antes do próximo post."""),

# ---------------------------------------------------------------- 15 sex
dict(id="j15", dia=15, molde="C",
 slides=[
  dict(t="capa", titulo="Antes de contratar uma agência, *pergunte isso.*", sub="6 perguntas. Salva pra próxima reunião."),
  dict(t="check", chapeu="Quem e como", itens=["Quem vai cuidar da minha conta no dia a dia?","Como eu aprovo os posts antes de sair?","Em quanto tempo vocês respondem minhas mensagens?"]),
  dict(t="check", chapeu="Resultado e saída", itens=["O que vocês me mostram todo mês?","Posso ver clientes parecidos comigo?","Se eu sair, o perfil e os arquivos ficam comigo?"]),
  dict(t="texto", titulo="Agência boa responde tudo isso *sem enrolar.*", sub="Se alguma resposta veio vaga, pergunte de novo antes de assinar."),
  dict(t="final", titulo="Qual dessas você *nunca perguntou?*", sub="Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
6 perguntas pra fazer antes de contratar uma agência. A última quase ninguém faz.

Salva pra próxima reunião. E vale pra Liga também: pode perguntar."""),

# ---------------------------------------------------------------- 16 sab
dict(id="j16", dia=16, molde="G", foto="evento-a-vida-e-hoje/apontando-letreiro.jpg",
 slides=[
  dict(t="capa", chapeu="O que eu mais vejo", titulo="O erro número 1 *no Instagram de empresa.*"),
  dict(t="texto", titulo="Não é foto feia.\nNão é legenda curta."),
  dict(t="texto", titulo="É *sumir.*", sub="Posta 5 dias seguidos, some 3 semanas e volta pedindo desculpa."),
  dict(t="texto", titulo="Quem segue esquece.\nE quem entra no perfil *acha que a empresa fechou.*"),
  dict(t="texto", chapeu="Regra mínima", titulo="Escolha um ritmo que você *aguenta por 3 meses.*", sub="3 posts fixos por semana valem mais que 7 numa semana e nenhum na outra."),
  dict(t="final", titulo="Qual ritmo cabe *na sua rotina?*", sub="Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
O erro que eu mais vejo no Instagram de empresa não é foto feia. É sumir.

Escolhe um ritmo que você aguenta por 3 meses e mantém. Qual cabe na sua rotina? Me conta aqui."""),

# ---------------------------------------------------------------- 17 dom
dict(id="j17", dia=17, molde="K",
 slides=[
  dict(t="capa", titulo="Reels com o celular\n*em 15 minutos.*", sub="Passo a passo pra quem nunca gravou."),
  dict(t="passos", de=1, itens=[("Escreva 3 frases.","O problema, a dica e o que fazer agora."),("Fique de frente pra uma janela.","Luz natural no rosto resolve."),("Celular em pé, na altura dos olhos.","Câmera de trás, se der.")]),
  dict(t="passos", de=4, itens=[("Grave uma frase por vez.","Errou? Grava só ela de novo."),("Junte no próprio Instagram.","E ponha a legenda automática."),("Comece pela frase mais forte.","Os primeiros segundos decidem se a pessoa fica.")]),
  dict(t="texto", titulo="O primeiro fica estranho.\n*O décimo fica bom.*", sub="Ninguém grava bem sem gravar muito."),
  dict(t="final", titulo="Salva e grava *hoje.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Reels com o celular em 15 minutos, em 6 passos. Sem equipamento, sem editor.

O primeiro fica estranho. O décimo fica bom. Salva e grava hoje."""),

# ---------------------------------------------------------------- 18 seg
dict(id="j18", dia=18, molde="A", caso="04", empresa="TOYS \"R\" US",
 slides=[
  dict(t="capa", gancho="Ela deixou a Amazon\n*vender por ela na internet.*"),
  dict(t="ficha", ficha=[("caso nº","04"),("setor","brinquedos"),("ano","2000"),("local","Nova Jersey, EUA")], texto="Em 2000, uma das maiores redes de brinquedos dos EUA fechou um acordo de *10 anos com a Amazon.*"),
  dict(t="texto", texto="A Amazon virou a loja online dela.\n\nEm vez de montar a própria, a Toys \"R\" Us *deixou a Amazon cuidar disso.*"),
  dict(t="texto", texto="Em 2004, as duas foram parar *na Justiça.*", sub="A parceria acabou. E a internet não esperou a Toys \"R\" Us se arrumar."),
  dict(t="ano", ano="2017", texto="Em setembro de 2017, a Toys \"R\" Us pediu recuperação judicial, com dívida alta e perdendo cliente pra loja online."),
  dict(t="licao", antes="Dá pra terceirizar tarefa.", texto="*Não dá pra terceirizar* o contato com o seu cliente."),
  dict(t="salva", titulo="2 perguntas pra fazer hoje:", itens=["Quem tem o contato do meu cliente: eu ou a plataforma?","Se um app sair do ar amanhã, eu consigo falar com os meus clientes?"]),
  dict(t="final", texto="Toda segunda tem *caso novo.*", sub="Onde fica a lista dos seus clientes hoje? Me conta."),
 ],
 legenda="""@o.ighormiranda
Caso Arquivado 04: a Toys "R" Us. Em 2000, fechou um acordo de 10 anos pra Amazon ser a loja online dela. Em 2004, as duas brigaram na Justiça. Em 2017, pediu recuperação judicial.

Dá pra terceirizar tarefa. Não dá pra terceirizar o contato com o seu cliente.

Salva a tela 7. Toda segunda tem caso novo.

Fontes: NBC News (decisão da Justiça de Nova Jersey sobre o acordo) e Bloomberg (19/09/2017)."""),

# ---------------------------------------------------------------- 19 ter
dict(id="j19", dia=19, molde="B",
 slides=[
  dict(t="capa", titulo="Proposta que demora 2 dias *esfria o cliente.*", sub="Monte a base em 10 minutos com este pedido.", bolha="Me manda a proposta?"),
  dict(t="prompt", titulo="Copia e cola:", prompt="Monte uma proposta comercial para [cliente], que precisa de [problema]. Vou entregar: [lista]. Prazo: [x]. Valor: [y].\n\nEstrutura: o problema dele em 2 frases, o que entregamos, como funciona, prazo, valor e próximo passo. Linguagem simples, sem jargão."),
  dict(t="prompt", titulo="Depois, peça:", prompt="Agora leia como se fosse o cliente. Que dúvidas ele teria antes de aceitar?"),
  dict(t="texto", titulo="Responda essas dúvidas *na própria proposta.*", sub="Cada dúvida respondida antes é uma reunião a menos."),
  dict(t="texto", titulo="A IA monta a base.\n*O preço e a promessa são seus.*"),
  dict(t="final", titulo="Salva pra *próxima proposta.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Proposta que demora 2 dias esfria o cliente. Com os 2 pedidos das telas 2 e 3, a base fica pronta em 10 minutos.

A IA monta a base. O preço e a promessa são seus. Salva pra próxima proposta."""),

# ---------------------------------------------------------------- 20 qua
dict(id="j20", dia=20, molde="D",
 slides=[
  dict(t="capa", titulo="4 mitos sobre *o Instagram da sua empresa*"),
  dict(t="mito", mito="Pra crescer, tem que dançar.", verdade="Tem que ser útil. Dica que resolve problema também é compartilhada."),
  dict(t="mito", mito="Postar todo dia cansa o seguidor.", verdade="O que cansa é post igual. Variar assunto e formato segura a atenção."),
  dict(t="mito", mito="Hashtag faz o post explodir.", verdade="Ajuda pouco. Pesa mais o post que a pessoa salva e manda pra alguém."),
  dict(t="mito", mito="Só vende quem tem muito seguidor.", verdade="Perfil pequeno e claro vende. O que importa é ser seguido pelo cliente certo."),
  dict(t="texto", chapeu="Teste da semana", titulo="Antes de postar, pergunte: *alguém mandaria isso pra um amigo?*", sub="Se a resposta é não, reescreve."),
  dict(t="final", titulo="Qual desses *você acreditava?*", sub="Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
4 mitos sobre o Instagram de empresa que ainda fazem muita gente desistir.

Teste da semana: antes de postar, pergunta se alguém mandaria aquilo pra um amigo. Qual desses você acreditava?"""),

# ---------------------------------------------------------------- 21 qui
dict(id="j21", dia=21, molde="F", heroi="Replay", arte="Replay - LP 9x16 (OFICIAL).png",
 slides=[
  dict(t="capa", chapeu="Conheça os superagentes", titulo="Replay:\n*ele ouve a venda que não fechou.*"),
  dict(t="explica"),
  dict(t="texto", titulo="O Replay lê a transcrição da reunião de venda e *mostra onde o cliente esfriou.*"),
  dict(t="texto", titulo="Ele dá nota pra cada etapa da conversa e *sugere o que dizer na próxima.*"),
  dict(t="lista", titulo="Faça o seu replay:", itens=["Grave a próxima reunião, com permissão do cliente.","Leia a transcrição.","Marque onde apareceu a primeira pergunta de preço e o que você respondeu."]),
  dict(t="final", titulo="Quem revê a própria venda *vende melhor na próxima.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Este é o Replay, o superagente que revê as reuniões de venda e mostra onde o cliente esfriou. Os superagentes são personagens: cada um representa uma etapa do trabalho aqui na Liga.

Faz o seu replay com os 3 passos da tela 5."""),

# ---------------------------------------------------------------- 22 sex
dict(id="j22", dia=22, molde="C",
 slides=[
  dict(t="capa", titulo="O seu Instagram *vende* ou só *existe?*", sub="7 sinais. Conta quantos você tem."),
  dict(t="check", chapeu="Quem chega entende?", itens=["A bio diz o que você faz e pra quem.","A foto de perfil é clara: logo ou rosto.","Os posts fixados explicam quem você é."]),
  dict(t="check", chapeu="Quem quer comprar consegue?", itens=["O link da bio leva direto pro WhatsApp ou pra agenda.","Os destaques respondem preço, endereço e como funciona.","Tem prova: avaliação, depoimento ou antes e depois.","Todo post termina dizendo o que fazer."]),
  dict(t="texto", titulo="Faltou mais de 3?", sub="Arruma um por dia nesta semana. Ou deixa a Liga arrumar pra você: link na bio."),
  dict(t="final", titulo="Quantos *você tem?*", sub="Comenta o número."),
 ],
 legenda="""@o.ighormiranda
O seu Instagram vende ou só existe? 7 sinais pra conferir hoje.

Faltou mais de 3? Arruma um por dia nesta semana. Ou deixa a Liga arrumar pra você: o link está na bio.

Comenta quantos você tem."""),

# ---------------------------------------------------------------- 23 sab
dict(id="j23", dia=23, molde="G", foto="jaqueta-externa/olhando-lado.jpg",
 slides=[
  dict(t="capa", chapeu="Se fosse hoje", titulo="Se eu abrisse uma empresa hoje, *faria isso no 1º mês.*"),
  dict(t="num", k=1, titulo="Semana 1", sub="Perfil no Google e no Instagram dizendo o que eu faço, onde e pra quem."),
  dict(t="num", k=2, titulo="Semana 2", sub="Conversar com 20 pessoas que podem comprar. Perguntar o que já tentaram e não deu certo."),
  dict(t="num", k=3, titulo="Semana 3", sub="Responder as 10 perguntas que mais apareceram. Cada resposta vira um post."),
  dict(t="num", k=4, titulo="Semana 4", sub="Pedir avaliação pra cada cliente atendido e pôr IA nas tarefas que se repetem."),
  dict(t="texto", titulo="Antes de anúncio, presença.\n*Antes de presença, conversa.*"),
  dict(t="final", titulo="Você faria *diferente?*", sub="Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
Se eu abrisse uma empresa hoje, faria isso no primeiro mês. Uma coisa por semana.

Antes de anúncio, presença. Antes de presença, conversa. Você faria diferente? Me conta."""),

# ---------------------------------------------------------------- 24 dom
dict(id="j24", dia=24, molde="I",
 slides=[
  dict(t="capa", titulo="Pediu desconto?\n*Não precisa baixar o preço.*", chat=[("c","Faz um desconto?")], rodape="digitando..."),
  dict(t="texto", titulo="Desconto sem motivo ensina o cliente *a sempre pedir.*", sub="3 respostas que mantêm o seu preço de pé:"),
  dict(t="chat", titulo="1. Troque preço *por escopo*", chat=[("e","Nesse valor eu consigo sem a segunda revisão, e fica R$ 700. Prefere assim?")]),
  dict(t="chat", titulo="2. Desconto *com contrapartida*", chat=[("e","À vista no Pix eu consigo 5%. No cartão fica o valor cheio.")]),
  dict(t="chat", titulo="3. Mantenha *e facilite*", chat=[("e","Esse é o valor justo pelo que eu entrego. Posso dividir em 3 vezes pra caber melhor.")]),
  dict(t="final", titulo="Qual dessas *você usa?*", sub="Exemplos criados para este post. Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
O cliente pediu desconto. Antes de baixar o preço, testa uma dessas 3 respostas.

Desconto sem motivo ensina o cliente a sempre pedir. Exemplos criados para este post. Qual você usa?"""),

# ---------------------------------------------------------------- 25 seg
dict(id="j25", dia=25, molde="A", caso="05", empresa="YAHOO!",
 slides=[
  dict(t="capa", gancho="Recusou US$ 44,6 bilhões.\n*Foi vendida por US$ 4,48 bi.*"),
  dict(t="ficha", ficha=[("caso nº","05"),("setor","internet"),("ano","2008"),("local","Califórnia, EUA")], texto="Antes do Google virar verbo, *muita gente entrava na internet pelo Yahoo.*"),
  dict(t="texto", texto="Em 2008, a Microsoft ofereceu\n*US$ 44,6 bilhões* pelo Yahoo."),
  dict(t="negado", texto="O Yahoo recusou."),
  dict(t="ano", ano="2017", texto="Nove anos depois, a Verizon comprou o Yahoo por US$ 4,48 bilhões.\n\nUm décimo da oferta recusada."),
  dict(t="licao", antes="Tamanho não é garantia.", texto="O que segura uma empresa é *continuar útil pro cliente.*"),
  dict(t="salva", titulo="2 perguntas pra fazer hoje:", itens=["Por que o cliente escolhe a minha empresa hoje?","Esse motivo ainda vai existir daqui a 3 anos?"]),
  dict(t="final", texto="Toda segunda tem *caso novo.*", sub="Você usava o Yahoo? Pra quê? Me conta."),
 ],
 legenda="""@o.ighormiranda
Caso Arquivado 05: o Yahoo. Em 2008, recusou US$ 44,6 bilhões da Microsoft. Em 2017, foi vendido à Verizon por US$ 4,48 bilhões.

Tamanho não é garantia. O que segura uma empresa é continuar útil pro cliente.

Salva a tela 7. Toda segunda tem caso novo.

Fonte: Axios (04/05/2021)."""),

# ---------------------------------------------------------------- 26 ter
dict(id="j26", dia=26, molde="B",
 slides=[
  dict(t="capa", titulo="O cliente sumiu?\n*Pergunta pra IA onde a conversa esfriou.*", sub="Funciona no ChatGPT, no Claude ou no Gemini.", bolha="Visualizou e não respondeu."),
  dict(t="texto", chapeu="Passo 1", titulo="Copie a conversa do WhatsApp.", sub="Tire o nome e o telefone do cliente antes de colar."),
  dict(t="prompt", titulo="Passo 2: copia e cola", prompt="Esta é uma conversa de venda que não fechou. Aponte o momento em que o cliente perdeu o interesse e o que eu poderia ter dito diferente.\n\nDepois, escreva uma mensagem curta pra retomar o contato sem parecer desesperado.\n\nConversa: [cole aqui]"),
  dict(t="texto", chapeu="Passo 3", titulo="Faça isso com *5 conversas.*", sub="O erro que se repete é o que você treina primeiro."),
  dict(t="final", titulo="Salva pro *próximo sumiço.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
O cliente sumiu? Cola a conversa (sem nome e telefone) na IA com o pedido da tela 3 e ela mostra onde a venda esfriou.

Faz com 5 conversas. O erro que se repete é o que você treina primeiro."""),

# ---------------------------------------------------------------- 27 qua
dict(id="j27", dia=27, molde="E",
 slides=[
  dict(t="capa", titulo="O cliente perguntou \"quanto custa?\".\n*Como você responde?*"),
  dict(t="ad", chapeu="Só o número", antes="R$ 350.", depois="Oi, Ana! Fica R$ 350, com a avaliação e o retorno inclusos. Tenho quinta às 15h ou sexta às 10h. Qual fica melhor?"),
  dict(t="ad", chapeu="O \"depende\"", antes="Depende. Me chama no privado.", depois="Depende do tamanho: fica entre R$ 200 e R$ 400. Me manda uma foto que eu te passo o valor certo em 10 minutos."),
  dict(t="ad", chapeu="O sumiço", antes="Vou ver e te falo.", depois="Vou confirmar com o fornecedor e te respondo até as 18h de hoje."),
  dict(t="lista", titulo="Resposta boa tem *3 partes:*", itens=["Valor ou faixa de valor.","O que está incluído.","Próximo passo, com dia e hora."]),
  dict(t="final", titulo="Salva e manda *pra quem atende* aí.", sub="Exemplos criados para este post."),
 ],
 legenda="""@o.ighormiranda
"Quanto custa?" é a pergunta que mais chega. 3 respostas antes e depois.

Resposta boa tem valor, o que está incluído e o próximo passo com dia e hora. Exemplos criados para este post.

Salva e manda pra quem atende o WhatsApp aí."""),

# ---------------------------------------------------------------- 28 qui
dict(id="j28", dia=28, molde="F", heroi="Shine e Shadow", arte="Shine e Shadow - LP 9x16 v2 (OFICIAL).png",
 slides=[
  dict(t="capa", chapeu="Conheça os superagentes", titulo="Shine e Shadow:\n*pra sua empresa ser achada.*"),
  dict(t="explica"),
  dict(t="texto", chapeu="Shine", titulo="Cuida do Google:", sub="site, Perfil da Empresa e o que aparece quando alguém procura o seu serviço."),
  dict(t="texto", chapeu="Shadow", titulo="Cuida das IAs:", sub="se o ChatGPT, o Gemini e as outras indicam a sua empresa quando alguém pergunta."),
  dict(t="texto", chapeu="Teste agora", titulo="Procure o nome da sua empresa no Google.", sub="O que aparece primeiro é o que o cliente vê antes de falar com você."),
  dict(t="final", titulo="Cliente que não te acha *compra de outro.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Estes são Shine e Shadow: um cuida de a sua empresa aparecer no Google, o outro de ela ser indicada pelas IAs. Os superagentes são personagens: cada um representa uma etapa do trabalho aqui na Liga.

Faz o teste da tela 5 agora e me conta o que apareceu."""),

# ---------------------------------------------------------------- 29 sex
dict(id="j29", dia=29, molde="C",
 slides=[
  dict(t="capa", titulo="Checklist pra sua empresa ser *indicada pelo ChatGPT*", sub="Cada vez mais cliente pergunta pra IA antes de comprar."),
  dict(t="check", chapeu="Na sua casa", itens=["Site dizendo o que você faz, onde e pra quem.","Página de perguntas e respostas no site.","Perfil da Empresa no Google completo."]),
  dict(t="check", chapeu="Fora da sua casa", itens=["Avaliações recentes e respondidas.","Mesmo nome, endereço e telefone em todo lugar.","Sua empresa citada em outros sites: imprensa, listas, parceiros."]),
  dict(t="texto", chapeu="Faz o teste", titulo="Pergunte pro ChatGPT: *qual a melhor [seu serviço] em [sua cidade]?*", sub="Sua empresa apareceu?"),
  dict(t="final", titulo="Apareceu ou *não apareceu?*", sub="Me conta aqui."),
 ],
 legenda="""@o.ighormiranda
Checklist pra sua empresa ser indicada pelo ChatGPT e pelas outras IAs. Metade é dentro do seu site, metade é fora.

Faz o teste da tela 4 e me conta: apareceu?"""),

# ---------------------------------------------------------------- 30 sab
dict(id="j30", dia=30, molde="G", foto="estudio-camisa-roxa/dedo-na-tempora.jpg",
 slides=[
  dict(t="capa", chapeu="Meu filtro", titulo="Antes de postar,\n*eu faço 3 perguntas.*"),
  dict(t="num", k=1, titulo="Pra quem é?", sub="Se eu não consigo imaginar uma pessoa, o post é pra ninguém."),
  dict(t="num", k=2, titulo="O que ela ganha?", sub="Uma dica, uma resposta, uma risada. Se não ganha nada, não para de rolar a tela."),
  dict(t="num", k=3, titulo="O que ela faz depois?", sub="Salvar, mandar pra alguém, comentar ou seguir. Sem pedido, ninguém faz nada."),
  dict(t="lista", titulo="Salva o *filtro:*", itens=["Pra quem é?","O que ela ganha?","O que ela faz depois?"]),
  dict(t="final", titulo="Passa o seu próximo post *por esse filtro.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Antes de postar, eu faço 3 perguntas: pra quem é, o que a pessoa ganha e o que ela faz depois.

Salva o filtro e passa o seu próximo post por ele."""),

# ---------------------------------------------------------------- 31 dom
dict(id="j31", dia=31, molde="K",
 slides=[
  dict(t="capa", titulo="Como pedir avaliação no Google\n*sem ser chato.*", sub="6 passos e uma mensagem pronta."),
  dict(t="passos", de=1, itens=[("Pegue o link de avaliação.","Fica no seu Perfil da Empresa, em \"Pedir avaliações\"."),("Peça na hora certa.","Logo depois de uma entrega boa, quando o cliente agradece."),("Mande uma mensagem curta.","Com o link, sem textão.")]),
  dict(t="passos", de=4, itens=[("Diga que é rápido.","\"Leva 1 minuto\" tira a preguiça."),("Responda toda avaliação.","Até as boas. Quem lê vê que tem gente cuidando."),("Nunca ofereça prêmio.","Brinde em troca de avaliação vai contra as regras do Google.")]),
  dict(t="chat", titulo="Mensagem *pronta:*", chat=[("e","Oi, João! Que bom que deu certo. Se puder, deixa a sua opinião no Google? Leva 1 minuto e ajuda muito a gente: [link]")]),
  dict(t="final", titulo="Salva e manda *pro próximo cliente.*", sub=SEGUE),
 ],
 legenda="""@o.ighormiranda
Como pedir avaliação no Google sem ser chato: 6 passos e uma mensagem pronta na tela 4.

E nunca ofereça brinde em troca de avaliação: vai contra as regras do Google.

Salva e manda pro próximo cliente."""),
]
