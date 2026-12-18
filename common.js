/* ==========================================================
   COMMON.JS v1.0 · Общая логика интерфейса
   Модалки, тосты, утилиты, хранилище, синхронизация вида.
   Страница подключает один раз. Логика едина для всех.
   ========================================================== */
(function(){
'use strict';

/* ---------- УТИЛИТЫ ---------- */
window.$=window.$||function(s){return document.querySelector(s)};
window.$$=window.$$||function(s){return Array.prototype.slice.call(document.querySelectorAll(s))};
window.esc=window.esc||function(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
window.purityNum=window.purityNum||function(p){var n=parseFloat(String(p||'0'));return isNaN(n)?0:n;};

/* ---------- ХРАНИЛИЩЕ ---------- */
window.STORE=(function(){
  var ok=false;
  try{localStorage.setItem('__c','1');localStorage.removeItem('__c');ok=true;}catch(e){}
  var m={};
  return{
    get:function(k){if(ok){try{return localStorage.getItem(k);}catch(e){ok=false;}}return m.hasOwnProperty(k)?m[k]:null;},
    set:function(k,v){m[k]=v;if(ok){try{localStorage.setItem(k,v);}catch(e){ok=false;}}},
    remove:function(k){delete m[k];if(ok){try{localStorage.removeItem(k);}catch(e){}}},
    ok:function(){return ok;}
  };
})();
window.rj=window.rj||function(k,f){
  try{var r=STORE.get(k);if(!r)return f;var p=JSON.parse(r);return p&&typeof p==='object'?p:f;}catch(e){return f;}
};

/* ---------- МОДАЛКИ ---------- */
var openModals=[];
window.openModal=function(id){
  var el=typeof id==='string'?$(id):id;
  if(!el)return;
  el.classList.add('open');
  if(openModals.indexOf(el)===-1)openModals.push(el);
  document.body.style.overflow='hidden';
};
window.closeModal=function(id){
  var el=typeof id==='string'?$(id):id;
  if(el){
    el.classList.remove('open');
    var i=openModals.indexOf(el);
    if(i!==-1)openModals.splice(i,1);
  }else{
    openModals.forEach(function(m){m.classList.remove('open');});
    openModals=[];
  }
  if(openModals.length===0)document.body.style.overflow='';
};
document.addEventListener('keydown',function(e){
  if(e.key==='Escape'&&openModals.length>0){
    var last=openModals[openModals.length-1];
    window.closeModal(last);
  }
});

/* ---------- ТОСТЫ ---------- */
var toastTimer=null;
window.showToast=function(msg,isErr){
  var t=$('.toast');
  if(!t){
    t=document.createElement('div');
    t.className='toast';
    document.body.appendChild(t);
  }
  t.textContent=msg;
  t.className='toast show'+(isErr?' err':'');
  clearTimeout(toastTimer);
  toastTimer=setTimeout(function(){t.className='toast'+(isErr?' err':'');},isErr?4200:2200);
};

/* ---------- СИНХРОНИЗАЦИЯ ВИДА С URL И НАВИГАЦИЕЙ ---------- */
window.syncViewToURL=function(view){
  var url=window.location.pathname+'?view='+encodeURIComponent(view);
  if(window.history&&window.history.replaceState)window.history.replaceState({},'',url);
  window.dispatchEvent(new Event('navrefresh'));
};
window.getViewFromURL=function(){
  var m=window.location.search.match(/[?&]view=([^&]+)/);
  return m?decodeURIComponent(m[1]):null;
};

/* ---------- СТАТИСТИКА ---------- */
window.renderStat=function(label,count,cls){
  return '<div class="stat"><b style="color:'+(cls||'var(--gold-hi)')+'">'+count+'</b><small>'+label+'</small></div>';
};

/* ---------- ЗАКРЫТИЕ МОДАЛКИ ПО КЛИКУ НА ОВЕРЛЕЙ ---------- */
document.addEventListener('click',function(e){
  if(e.target.classList&&e.target.classList.contains('modal-overlay')&&e.target.classList.contains('open')){
    window.closeModal(e.target);
  }
});

})();
