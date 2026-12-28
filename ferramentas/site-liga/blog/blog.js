{
const conta=()=>{const m=+document.getElementById('cm').value,l=+document.getElementById('cl').value,r=document.getElementById('cr');
 if(!(m>0&&l>0)){r.textContent='Preencha os dois valores para ver a conta.';return}
 const n=Math.ceil(m/l);r.innerHTML='<b>'+n.toLocaleString('pt-BR')+(n===1?' venda':' vendas')+'</b> a mais por mês '+(n===1?'paga':'pagam')+' a agência. Daí para cima, é ganho.'};
for(const i of ['cm','cl'])document.getElementById(i)?.addEventListener('input',conta);
for(const b of document.querySelectorAll('[data-copia]'))b.addEventListener('click',()=>{
 const t=[...document.querySelectorAll('.perguntas h3')].map((h,i)=>(i+1)+'. '+h.textContent).join('\n');
 navigator.clipboard.writeText(t).then(()=>b.textContent='Copiado. É só colar no WhatsApp',()=>b.textContent='Não deu para copiar. Selecione o texto acima')});
document.addEventListener('click',e=>{if(e.target.closest('a[href*="wa.me"]')&&window.fbq)fbq('track','Contact')});
}
