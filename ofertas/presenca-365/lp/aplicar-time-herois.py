# Acrescenta a seção "O time por trás de cada post" (5 heróis) ao corpo publicado da LP.
# uso: python3 aplicar-time-herois.py p365-ghl-body-publicado.html saida.html BASE_URL_img/time/
import sys
src,dst,base=sys.argv[1],sys.argv[2],sys.argv[3]
s=open(src).read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
css='''
/* ===== time de heróis (12/12/2026) ===== */
.team{margin-top:clamp(64px,8vw,104px);display:flex;flex-direction:column;gap:28px}
.team .head h3.disp{font-size:clamp(32px,4.4vw,58px)}
.heroes{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}
.hc{--c:#9B4DFF;position:relative;display:flex;flex-direction:column;gap:10px;background:linear-gradient(180deg,color-mix(in srgb,var(--c) 16%,#140E20),#140E20 62%);border:1px solid color-mix(in srgb,var(--c) 45%,transparent);border-radius:18px;padding:18px 16px 20px;transition:transform .25s,box-shadow .25s}
.hc:hover{transform:translateY(-4px);box-shadow:0 18px 50px color-mix(in srgb,var(--c) 30%,transparent)}
.hc img{width:min(132px,100%);height:auto;aspect-ratio:1;border-radius:50%;object-fit:cover;margin:0 auto 4px;border:2px solid var(--c);box-shadow:0 0 0 6px color-mix(in srgb,var(--c) 14%,transparent),0 0 42px color-mix(in srgb,var(--c) 55%,transparent)}
.hc .hn{font-family:var(--f-display);font-size:26px;line-height:1;text-transform:uppercase;text-align:center}
.hc .hr{font-family:var(--f-mono);font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--c);text-align:center}
.hc p{margin:0;font-size:14.5px;line-height:1.5;color:var(--muted)}
.hc.lead1{border-color:color-mix(in srgb,var(--c) 80%,transparent)}
.hc.lead1::before{content:"Comanda o time";position:absolute;top:-11px;left:50%;transform:translateX(-50%);white-space:nowrap;background:var(--sol);color:var(--ink);font-family:var(--f-mono);font-size:10.5px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;border-radius:999px;padding:3px 10px}
.team .demo{text-align:center}
@media (max-width:1020px){.heroes{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:640px){
 .heroes{grid-template-columns:minmax(0,1fr);gap:16px}
 .hc{display:grid;grid-template-columns:92px minmax(0,1fr);grid-template-rows:auto auto auto;column-gap:14px;row-gap:4px;align-items:start;padding:20px 16px}
 .hc img{grid-row:1/4;width:92px;height:92px;margin:0}
 .hc .hn,.hc .hr{text-align:left}
 .hc .hn{font-size:24px}
 .hc.lead1::before{left:16px;transform:none}
}
'''
one('</style>\n\n<div class="wrap top">', css+'</style>\n\n<div class="wrap top">')
H=[('mare-alta','Maré Alta','#9B4DFF','Estratégia e postagem','Monta o calendário do mês, posta todo dia no horário certo e vê o que deu certo pra fazer mais disso.','A Maré Alta, heroína de capa violeta, sorrindo'),
   ('supercopy','Supercopy','#12C6B0','Os textos','Escreve o gancho, o carrossel, a legenda e o roteiro do Reels. Palavra simples, que o seu cliente entende de primeira.','O Supercopy, rapaz de óculos grossos e traje turquesa, rindo'),
   ('grafite','Grafite','#B9C2CC','Arte e vídeo','Desenha os posts com a cara da sua marca e edita os Reels com os vídeos que você grava no celular.','O Grafite, rapaz de dreads com jaqueta cinza e brilho holográfico'),
   ('olho-vivo','Olho Vivo','#FF7B7B','Revisão','Confere cada post antes de chegar até você: erro de escrita, post repetido, informação errada. Ele revisa. Quem aprova é você.','O Olho Vivo, ruivo de óculos redondos e colete coral'),
   ('doutor-registro','Doutor Registro','#3F63FF','Seus pedidos','Anota tudo o que você pede nas reuniões com a Liga e transforma em tarefa com nome e data. Nada do que você pediu se perde.','O Doutor Registro, de óculos dourados e fone, com jaqueta azul')]
cards=''.join(f'''
        <li class="hc reveal{' lead1' if i==0 else ''}" style="--c:{c}"><img src="{base}{id}.webp" alt="{alt}" width="360" height="360" loading="lazy"><span class="hn">{n}</span><span class="hr">{r}</span><p>{t}</p></li>''' for i,(id,n,c,r,t,alt) in enumerate(H))
block=f'''
    <div class="team">
      <div class="head reveal">
        <span class="tag">O time por trás de cada post</span>
        <h3 class="disp">Ela não trabalha sozinha. <span class="sol">São cinco heróis no seu Instagram.</span></h3>
        <p class="lead">Cada post da Presença 365 passa por um time inteiro. Cada herói cuida de uma parte, do texto à revisão, e você só aprova.</p>
      </div>
      <ul class="heroes">{cards}
      </ul>
      <p class="demo">Personagens da Liga do Marketing. Cada um representa uma etapa do trabalho do nosso time.</p>
    </div>
'''
anchor='''        <li class="reveal"><span class="n">3</span><div><h3>Faz mais disso</h3><p>O mês seguinte nasce do que funcionou. Cada mês fica um pouco melhor que o anterior.</p></div></li>
      </ol>
    </div>
'''
one(anchor, anchor+block)
open(dst,'w').write(s)
print('ok',len(s))
