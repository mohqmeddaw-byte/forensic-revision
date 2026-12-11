(function(){
  var dataEl=document.getElementById('qbank');
  if(!dataEl) return;
  var ALL=JSON.parse(dataEl.textContent);
  var box=document.getElementById('quiz');
  var chipsEl=document.getElementById('chips');
  var state={list:[],i:0,filter:'all',revealed:false,picked:null,right:0,answered:0};
  var NAMES={mcq:'MCQ',fill:'Complete',short:'Short note',oral:'Oral'};
  function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
  function build(){
    var f=state.filter;
    state.list = (f==='all')?ALL.slice():ALL.filter(function(q){return q.t===f;});
    if(f!=='all'&&window.__shuffle) state.list=shuffle(state.list.slice());
    state.i=0;state.revealed=false;state.picked=null;state.right=0;state.answered=0;
    render();
  }
  function render(){
    if(!state.list.length){box.innerHTML='<div class="qbox"><p class="note">مفيش أسئلة بالشكل ده في القسم دا.</p></div>';return;}
    var q=state.list[state.i];
    var h='<div class="qbox">';
    h+='<div class="qhead"><span>سؤال '+(state.i+1)+' من '+state.list.length+'</span><span class="badge '+q.t+'">'+NAMES[q.t]+'</span></div>';
    h+='<div class="qtext">'+q.q+'</div>';
    if(q.t==='mcq'&&q.o){
      h+='<div class="opts">';
      for(var k=0;k<q.o.length;k++){
        var cls='opt';
        if(state.revealed){
          if(k===q.a) cls+=' ok';
          else if(k===state.picked) cls+=' no';
        }
        h+='<button class="'+cls+'" data-opt="'+k+'">'+q.o[k]+'</button>';
      }
      h+='</div>';
    }
    h+='<div class="ans'+(state.revealed?' show':'')+'"><div class="lbl">الإجابة</div><div>'+q.aText+'</div>'+(q.ref?'<div class="ref">'+q.ref+'</div>':'')+'</div>';
    h+='<div class="qnav">';
    h+='<button class="btn ghost" id="prev"'+(state.i===0?' disabled':'')+'>السابق</button>';
    h+='<button class="btn amber" id="reveal">'+(state.revealed?'سؤال تاني':'وريني الإجابة')+'</button>';
    h+='<button class="btn" id="next">'+(state.i===state.list.length-1?'خلصنا':'التالي')+'</button>';
    h+='</div></div>';
    h+='<div class="prog"><i style="width:'+((state.i+1)/state.list.length*100)+'%"></i></div>';
    if(state.answered>0) h+='<p class="note">MCQ: '+state.right+' صح من '+state.answered+'</p>';
    box.innerHTML=h;
    document.getElementById('reveal').onclick=function(){
      if(state.revealed){ state.revealed=false; state.i=(state.i+1)%state.list.length; state.picked=null; render(); }
      else { state.revealed=true; render(); }
    };
    document.getElementById('next').onclick=function(){ state.i=(state.i+1)%state.list.length; state.revealed=false; state.picked=null; render(); };
    document.getElementById('prev').onclick=function(){ if(state.i>0){state.i--;state.revealed=false;state.picked=null;render();} };
    Array.prototype.forEach.call(box.querySelectorAll('[data-opt]'),function(b){
      b.onclick=function(){
        if(state.revealed) return;
        var k=parseInt(b.getAttribute('data-opt'),10);
        state.picked=k; state.revealed=true; state.answered++;
        if(k===q.a) state.right++;
        render();
      };
    });
  }
  if(chipsEl){
    Array.prototype.forEach.call(chipsEl.querySelectorAll('.chip'),function(c){
      c.onclick=function(){
        Array.prototype.forEach.call(chipsEl.querySelectorAll('.chip'),function(x){x.classList.remove('on');});
        c.classList.add('on');
        state.filter=c.getAttribute('data-f');
        build();
      };
    });
  }
  var sh=document.getElementById('shuffle');
  if(sh) sh.onclick=function(){ window.__shuffle=!window.__shuffle; sh.textContent=window.__shuffle?'خلط الأسئلة: شغال':'خلط الأسئلة: مقفول'; build(); };
  var ra=document.getElementById('revealAll');
  if(ra) ra.onclick=function(){
    var all=document.querySelectorAll('details.det');
    var open=all[0]&&all[0].hasAttribute('open');
    Array.prototype.forEach.call(all,function(d){ if(open) d.removeAttribute('open'); else d.setAttribute('open',''); });
    ra.textContent=open?'افتح التفاصيل كلها':'اقفل التفاصيل كلها';
  };
  build();
})();
