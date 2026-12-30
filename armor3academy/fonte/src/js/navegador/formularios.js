/* Envio dos formulários. Sem FORM_ENDPOINT (prévia), nada é enviado. */
function bindForms(){document.querySelectorAll('form.f').forEach(function(f){f.addEventListener('submit',function(e){e.preventDefault();if(f.website&&f.website.value)return;if(!f.reportValidity())return;
 var ok=f.querySelector('.ok'),t=C[cur.l].form;if(!FORM_ENDPOINT){f.classList.add('sent');return}
 var d={form:f.getAttribute('data-form'),page:location.href,site_language:cur.l};[].forEach.call(f.elements,function(x){if(x.name&&x.name!=='website')d[x.name]=x.type==='checkbox'?x.checked:x.value});
 var b=f.querySelector('button[type=submit]');b.disabled=true;
 fetch(FORM_ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)}).then(function(r){if(!r.ok)throw 0;ok.textContent=t.done;f.classList.add('sent');f.reset()}).catch(function(){ok.textContent=t.err;f.classList.add('sent')}).then(function(){b.disabled=false})})})}
