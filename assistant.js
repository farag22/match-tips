<script>
(function(){
  var API='https://site.api.espn.com/apis/site/v2/sports/soccer/';
  function poisson(k,l){var p=Math.exp(-l);for(var i=1;i<=k;i++)p*=l/i;return p;}
  function probs(lh,la){var ph=0,pd=0,pa=0;for(var i=0;i<=8;i++){for(var j=0;j<=8;j++){var p=poisson(i,lh)*poisson(j,la);if(i>j)ph+=p;else if(i===j)pd+=p;else pa+=p;}}var t=ph+pd+pa;return [ph/t,pd/t,pa/t];}
  function liveProbs(lh,la,minute,sh,sa){
    var frac=Math.max(0.06,Math.min(1,(90-Math.max(0,minute))/90));
    var ph=0,pd=0,pa=0;
    for(var i=0;i<=6;i++){for(var j=0;j<=6;j++){var p=poisson(i,lh*frac)*poisson(j,la*frac);
      var H=sh+i,A=sa+j;if(H>A)ph+=p;else if(H===A)pd+=p;else pa+=p;}}
    var t=ph+pd+pa;return [ph/t,pd/t,pa/t];
  }
  function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
  function refresh(card){
    var ev=card.getAttribute('data-ev'),lg=card.getAttribute('data-lg');
    if(!ev||!lg)return;
    var lh=parseFloat(card.getAttribute('data-lh')),la=parseFloat(card.getAttribute('data-la'));
    fetch(API+lg+'/summary?event='+ev).then(function(r){return r.json();}).then(function(d){
      var hdr=d.header||{}, comps=(hdr.competitions||[{}])[0];
      var st=(comps.status||{}).type||{};
      var minute=parseInt(((comps.status||{}).displayClock||'0'),10)||0;
      var sc=[0,0];
      (comps.competitors||[]).forEach(function(c){if(c.homeAway==='home')sc[0]=parseInt(c.score,10)||0;else sc[1]=parseInt(c.score,10)||0;});
      var mEl=card.querySelector('.sc'); if(mEl) mEl.textContent=sc[0]+' - '+sc[1];
      var stEl=card.querySelector('.stt');
      if(stEl){stEl.textContent=(st.shortDetail||st.detail||'مباشر');}
      var ke=(d.keyEvents||[]).slice(-12).filter(function(e){var t=((e.type||{}).text)||'';return /Goal|Card|Substitution|Penalty/i.test(t);});
      var box=card.querySelector('.ev');
      if(box){box.innerHTML='';
        ke.slice(-4).reverse().forEach(function(e){
          var row=el('div','evrow');
          row.appendChild(el('span','evm',(e.clock||{}).displayValue||''));
          row.appendChild(el('span','evt',((e.type||{}).text||'')+' · '+((e.text||'').slice(0,90))));
          box.appendChild(row);
        });
      }
      var wp=card.querySelector('.wp');
      if(wp){
        var p=liveProbs(lh,la,minute,sc[0],sc[1]);
        wp.innerHTML='<span>فرصة فوز '+card.getAttribute('data-h')+' '+Math.round(p[0]*100)+'%</span>'+
                     '<span>تعادل '+Math.round(p[1]*100)+'%</span>'+
                     '<span>فوز '+card.getAttribute('data-a')+' '+Math.round(p[2]*100)+'%</span>';
      }
    }).catch(function(){});
  }
  function pollAll(){document.querySelectorAll('.card.live[data-ev]').forEach(refresh);}
  if(document.querySelector('.card.live[data-ev]')){pollAll();setInterval(function(){if(!document.hidden)pollAll();},15000);document.addEventListener('visibilitychange',function(){if(!document.hidden)pollAll();});}

  /* المساعد */
  var data=[];
  try{data=JSON.parse(document.getElementById('mt-data').textContent);}catch(e){data=[];}
  var btn=el('button','askbtn','المساعد الذكي');btn.type='button';document.body.appendChild(btn);
  var sheet=el('div','sheet');
  sheet.innerHTML='<div class="sh"><div class="sht">المساعد الذكي</div><div class="shx">إغلاق</div></div>'+
   '<div class="shb" id="shb"></div>'+
   '<form class="shf"><input type="text" placeholder="اكتب اسم فريق أو مباراة… مثال: الأهلي"><button type="submit">اسأل</button></form>';
  document.body.appendChild(sheet);
  var body=sheet.querySelector('#shb'), input=sheet.querySelector('input');
  function close(){sheet.classList.remove('open');}
  btn.onclick=function(){sheet.classList.add('open');input.focus();if(!body.dataset.init){body.dataset.init='1';body.innerHTML='<div class="msg">اسألني عن أي مباراة النهاردة: اكتب اسم فريق، وأنا أقولك التوقع والاحتمالات والركنيات والكروت والسبب.</div>';}};
  sheet.querySelector('.shx').onclick=close;
  function norm(s){return (s||'').replace(/[أإآ]/g,'ا').replace(/ى/g,'ي').replace(/\s+/g,' ').trim();}
  function answer(q){
    var nq=norm(q);
    var hit=data.filter(function(m){return norm(m.h).indexOf(nq)>-1||norm(m.a).indexOf(nq)>-1||nq.indexOf(norm(m.h))>-1||nq.indexOf(norm(m.a))>-1;});
    if(!hit.length){return '<div class="msg">مش لاقي مباراة بالاسم ده النهاردة. جرّب اسم تاني من أسماء الفرق في الصفحة.</div>';}
    var m=hit[0];
    var out='<div class="ans"><div class="ansh">'+m.h+' × '+m.a+'</div>';
    out+='<div class="ansl">'+(m.lg||'')+' · '+(m.kick||'')+'</div>';
    if(m.state==='post'){out+='<div class="ansr">النتيجة النهائية: '+m.sh+' - '+m.sa+'</div>';}
    out+='<div class="ansr">التوقع: <b>'+m.pick+'</b> · ثقة '+m.conf+'% · النتيجة الأكثر ترجيحًا '+m.score+'</div>';
    out+='<div class="ansg"><div><b>'+Math.round(m.hp*100)+'%</b><span>فوز '+m.h+'</span></div><div><b>'+Math.round(m.dp*100)+'%</b><span>تعادل</span></div><div><b>'+Math.round(m.ap*100)+'%</b><span>فوز '+m.a+'</span></div></div>';
    out+='<div class="ansg"><div><b>'+m.lh+'</b><span>أهداف '+m.h+'</span></div><div><b>'+m.la+'</b><span>أهداف '+m.a+'</span></div><div><b>'+m.ch+' - '+m.ca+'</b><span>ركنيات</span></div><div><b>'+m.kh+' - '+m.ka+'</b><span>كروت</span></div></div>';
    out+='<div class="answhy">'+m.why+'</div>';
    out+='<div class="ansd">تقديرات مبنية على فورمة آخر ٥ مباريات ومعدلات الأهداف والركنيات والكروت وأرض الملعب. مش ضمان.</div></div>';
    return out;
  }
  sheet.querySelector('form').onsubmit=function(e){e.preventDefault();var q=input.value.trim();if(!q)return;
    body.innerHTML=answer(q);body.scrollTop=0;};
})();
</script>
