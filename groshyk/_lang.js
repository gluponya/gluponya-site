(function(){
  var root=document.documentElement;
  var hasEn=!!document.querySelector('[data-set-lang="en"]');
  function pick(h){return h.indexOf("#ru")===0?"ru":(hasEn&&h.indexOf("#en")===0)?"en":""}
  function set(l){
    root.setAttribute("data-lang",l);
    root.lang=l;
    document.querySelectorAll("[data-set-lang]").forEach(function(b){b.classList.toggle("on",b.dataset.setLang===l)});
    var h=location.hash;
    if(l!=="uk"){if(h.indexOf("#"+l)!==0)history.replaceState(null,"",location.pathname+"#"+l)}
    else if(pick(h))history.replaceState(null,"",location.pathname);
    // посилання на політику й умови ведуть на ту саму мову
    document.querySelectorAll('a[href^="/groshyk/privacy/"],a[href^="/groshyk/terms/"]').forEach(function(a){
      var p=a.getAttribute("href").split("#"),tail=p[1]||"";
      if(tail&&tail!=="ru"&&tail!=="en")return;
      a.setAttribute("href",p[0]+(l==="uk"?"":"#"+l));
    });
  }
  var a=root.getAttribute("data-lang");
  set(a==="ru"?"ru":(a==="en"&&hasEn)?"en":"uk");
  document.querySelectorAll("[data-set-lang]").forEach(function(b){b.addEventListener("click",function(){set(b.dataset.setLang)})});
  window.addEventListener("hashchange",function(){var l=pick(location.hash);if(l)set(l)});
})();
