(function(){
  var $=function(s,r){return (r||document).querySelector(s)},$$=function(s,r){return [].slice.call((r||document).querySelectorAll(s))};

  /* header */
  var head=$('.head'),menu=$('#menuBtn');
  var stick=function(){head.classList.toggle('is-stuck',window.scrollY>40)};
  stick();addEventListener('scroll',stick,{passive:true});
  menu.addEventListener('click',function(){var o=head.classList.toggle('is-open');menu.setAttribute('aria-expanded',o)});
  $$('.nav a').forEach(function(a){a.addEventListener('click',function(){head.classList.remove('is-open');menu.setAttribute('aria-expanded','false')})});

  var setH=function(){document.documentElement.style.setProperty('--head-h',head.offsetHeight+'px')};
  setH();addEventListener('resize',setH);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(setH);

  /* light / funky */
  var lk=$('#look'),root=document.documentElement,LOOKS=['light','sage','fresh','night','lakeside'];
  if(lk){lk.value=LOOKS.indexOf(root.dataset.mode)>0?root.dataset.mode:'light';
  lk.addEventListener('change',function(){var v=lk.value;if(v==='light')delete root.dataset.mode;else root.dataset.mode=v;try{localStorage.setItem('jhc-mode',v)}catch(e){}setH();setTimeout(setH,300)});}

  /* tabs */
  function pick(list,tab,focus){
    $$('[role=tab]',list).forEach(function(t){
      var on=t===tab;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;
      document.getElementById(t.getAttribute('aria-controls')).hidden=!on;
    });
    if(focus)tab.focus();
    if(tab.scrollIntoView&&list.scrollWidth>list.clientWidth)list.scrollTo({left:tab.offsetLeft-list.offsetLeft-16,behavior:'smooth'});
  }
  $$('[role=tablist]').forEach(function(list){
    var tabs=$$('[role=tab]',list);
    tabs.forEach(function(t,i){
      t.addEventListener('click',function(){pick(list,t)});
      t.addEventListener('keydown',function(e){
        var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(!d)return;
        e.preventDefault();pick(list,tabs[(i+d+tabs.length)%tabs.length],true);
      });
    });
  });
  (function(){var m=/[?&]tab=(\w+)/.exec(location.search),list=$('[data-tabs=act]');if(m&&list){var t=$('[data-key="'+m[1]+'"]',list);if(t)pick(list,t)}})();

  /* rails */
  $$('[data-rail]').forEach(function(r){
    var track=$('.rail__track',r);
    var go=function(d){var c=track.firstElementChild;track.scrollBy({left:d*(c.getBoundingClientRect().width+16)*(innerWidth>820?2:1),behavior:'smooth'})};
    $$('.rail__btn',r).forEach(function(b){b.addEventListener('click',function(){go(+b.dataset.dir)})});
    track.addEventListener('keydown',function(e){if(e.key==='ArrowRight'){e.preventDefault();go(1)}if(e.key==='ArrowLeft'){e.preventDefault();go(-1)}});
  });

  /* map */
  var lit={johnson:['50015'],burlington:['50007'],respite:['50007']};
  function place(k){
    $$('.place').forEach(function(p){p.classList.toggle('is-on',p.dataset.place===k)});
    $$('.pin').forEach(function(p){p.classList.toggle('is-on',p.dataset.pin===k)});
    $$('.vmap__county').forEach(function(c){c.classList.toggle('is-lit',lit[k].indexOf(c.dataset.id)>-1)});
  }
  $$('.place').forEach(function(p){['click','mouseenter','focus'].forEach(function(ev){p.addEventListener(ev,function(){place(p.dataset.place)})})});
  $$('.pin').forEach(function(p){['click','mouseenter'].forEach(function(ev){p.addEventListener(ev,function(){place(p.dataset.pin)})})});
  place('johnson');

  /* forms: preview only */
  $$('form.form').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();var d=$('.form__done',f);
    if(!d){d=document.createElement('p');d.className='form__done';d.setAttribute('role','status');f.appendChild(d)}
    d.textContent=f.dataset.done;
  })});
  var gl=$('#giftLine');
  function gift(){var a=+($('input[name=g-amt]:checked').value),m=$('#g-month').checked,k=Math.round(a/10);
    gl.textContent='$'+a+(m?' a month':'')+' is about '+k+' overdose reversal kit'+(k>1?'s':'')+(m?' every month.':'.')}
  $$('#p-give input').forEach(function(i){i.addEventListener('change',gift)});

  /* languages */
  var T=window.__I18N__;
  var nodes=$$('[data-i18n]');T.en={};
  nodes.forEach(function(n){T.en[n.dataset.i18n]=n.innerHTML});
  function setLang(l){
    if(!T[l])l='en';
    nodes.forEach(function(n){var v=T[l][n.dataset.i18n]||T.en[n.dataset.i18n];n.innerHTML=v});
    document.documentElement.lang=l;$('#lang').value=l;
    try{localStorage.setItem('jhc-lang',l)}catch(e){}
  }
  $('#lang').addEventListener('change',function(e){setLang(e.target.value)});
  var saved=null;try{saved=localStorage.getItem('jhc-lang')}catch(e){}
  if(saved&&saved!=='en')setLang(saved);
})();
