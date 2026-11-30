(function(){
  var r=document.documentElement,k="este-fs",lv=0;
  try{lv=+localStorage.getItem(k)||0}catch(e){}
  function ap(){r.style.setProperty("--fs",[1.0625,1.25,1.4][lv]+"rem")}
  ap();
  var b=document.getElementById("fs");
  if(b)b.addEventListener("click",function(){lv=(lv+1)%3;ap();try{localStorage.setItem(k,lv)}catch(e){}});
  var d=document.createElement("dialog");
  d.innerHTML='<button type="button">Schließen</button><img alt="">';
  document.body.appendChild(d);
  var im=d.querySelector("img");
  d.querySelector("button").onclick=function(){d.close()};
  d.addEventListener("click",function(e){if(e.target===d)d.close()});
  document.querySelectorAll(".g").forEach(function(g){
    g.addEventListener("click",function(){im.src=g.dataset.src;im.alt=g.dataset.alt;d.showModal()});
  });
})();
