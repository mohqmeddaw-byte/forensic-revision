(function(){
  var cards=document.querySelectorAll('.pic');
  Array.prototype.forEach.call(cards,function(c){
    var b=c.querySelector('.reveal');
    if(!b) return;
    b.onclick=function(){
      var nm=c.querySelector('.nm'), ex=c.querySelector('.ex');
      if(nm) nm.classList.add('show');
      if(ex) ex.classList.add('show');
      b.style.display='none';
    };
  });
  var hide=document.getElementById('hideAll');
  if(hide) hide.onclick=function(){
    Array.prototype.forEach.call(cards,function(c){
      var nm=c.querySelector('.nm'); if(nm) nm.classList.remove('show');
      var ex=c.querySelector('.ex'); if(ex) ex.classList.remove('show');
      var b=c.querySelector('.reveal'); if(b) b.style.display='';
    });
  };
  var sh=document.getElementById('shuffleCards');
  if(sh) sh.onclick=function(){
    var wrap=document.querySelector('.pics');
    var arr=Array.prototype.slice.call(wrap.children);
    for(var i=arr.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));wrap.appendChild(arr[j]);arr.splice(j,1);}
  };
})();
