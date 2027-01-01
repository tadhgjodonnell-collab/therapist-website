(function(){
  var header=document.querySelector('header.site');
  var burger=document.getElementById('burger');
  if(burger){burger.addEventListener('click',function(){
    var open=header.classList.toggle('open');
    burger.setAttribute('aria-expanded',open?'true':'false');
  });}
  // dropdowns: click to toggle (works desktop + mobile + keyboard)
  var dds=Array.prototype.slice.call(document.querySelectorAll('.dd'));
  function closeAll(){ dds.forEach(function(d){d.setAttribute('data-open','false');var c=d.querySelector('.dd-caret');if(c)c.setAttribute('aria-expanded','false');}); }
  dds.forEach(function(dd){
    var btn=dd.querySelector('.dd-caret');
    if(!btn) return;
    btn.addEventListener('click',function(e){
      e.stopPropagation(); e.preventDefault();
      var open=dd.getAttribute('data-open')==='true';
      closeAll();
      dd.setAttribute('data-open',open?'false':'true');
      btn.setAttribute('aria-expanded',open?'false':'true');
    });
  });
  document.addEventListener('click',closeAll);
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'){ closeAll(); if(header&&header.classList.contains('open')){header.classList.remove('open');if(burger)burger.setAttribute('aria-expanded','false');} }});
  // close mobile menu on nav link tap
  document.querySelectorAll('.nav a').forEach(function(a){a.addEventListener('click',function(){ if(header)header.classList.remove('open'); if(burger)burger.setAttribute('aria-expanded','false'); });});

  // testimonials: one at a time, auto-rotating, with dots, arrows and swipe
  Array.prototype.slice.call(document.querySelectorAll('[data-carousel]')).forEach(function(car){
    var slides = Array.prototype.slice.call(car.querySelectorAll('.tcar-slide'));
    var dotwrap = car.querySelector('.tcar-dots');
    var track = car.querySelector('.tcar-track');
    if (!slides.length || !dotwrap || !track) return;
    var i = 0, timer = null;
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // prev / next arrows
    function arrow(dir, label){
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'tcar-arrow tcar-' + dir;
      b.setAttribute('aria-label', label);
      b.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="' + (dir === 'prev' ? 'M15 5l-7 7 7 7' : 'M9 5l7 7-7 7') + '"/></svg>';
      b.addEventListener('click', function(){ dir === 'prev' ? prev() : next(); restart(); });
      return b;
    }
    track.appendChild(arrow('prev', 'Previous testimonial'));
    track.appendChild(arrow('next', 'Next testimonial'));

    var dots = slides.map(function(s, n){
      var b = document.createElement('button');
      b.type = 'button'; b.setAttribute('role', 'tab');
      b.setAttribute('aria-label', 'Testimonial ' + (n + 1));
      b.addEventListener('click', function(){ show(n); restart(); });
      dotwrap.appendChild(b);
      return b;
    });
    function show(n){
      i = (n + slides.length) % slides.length;
      slides.forEach(function(s, k){
        s.classList.toggle('is-on', k === i);
        dots[k].classList.toggle('is-on', k === i);
        dots[k].setAttribute('aria-selected', k === i ? 'true' : 'false');
      });
    }
    function next(){ show(i + 1); }
    function prev(){ show(i - 1); }
    function start(){ if (!reduce && slides.length > 1 && !timer) timer = setInterval(next, 7000); }
    function stop(){ if (timer){ clearInterval(timer); timer = null; } }
    function restart(){ stop(); start(); }

    // keyboard arrows
    car.setAttribute('tabindex', '0');
    car.addEventListener('keydown', function(e){
      if (e.key === 'ArrowLeft'){ prev(); restart(); }
      else if (e.key === 'ArrowRight'){ next(); restart(); }
    });

    // touch / pointer swipe
    var x0 = null;
    track.addEventListener('pointerdown', function(e){ x0 = e.clientX; stop(); });
    track.addEventListener('pointerup', function(e){
      if (x0 === null) return;
      var dx = e.clientX - x0; x0 = null;
      if (dx <= -40) next();
      else if (dx >= 40) prev();
      restart();
    });
    track.addEventListener('pointercancel', function(){ x0 = null; start(); });

    car.addEventListener('mouseenter', stop);
    car.addEventListener('mouseleave', start);
    car.addEventListener('focusin', stop);
    car.addEventListener('focusout', start);
    show(0); start();
  });

  // homepage hero: give the overlaid header a background once scrolled
  if(header){
    var onScroll=function(){ header.classList.toggle('scrolled', window.scrollY > 40); };
    onScroll();
    window.addEventListener('scroll', onScroll, {passive:true});
  }

  // read-more panels: when opened, bring the revealed text into view
  Array.prototype.slice.call(document.querySelectorAll('details.more')).forEach(function(d){
    d.addEventListener('toggle',function(){
      if(d.open){ setTimeout(function(){ try{ d.scrollIntoView({behavior:'smooth',block:'nearest'}); }catch(e){} }, 60); }
    });
  });

  // recovery stories: only one open at a time within each group, and keep the opened one in view
  Array.prototype.slice.call(document.querySelectorAll('.stories')).forEach(function(group){
    var items=Array.prototype.slice.call(group.querySelectorAll('details'));
    items.forEach(function(d){
      d.addEventListener('toggle',function(){
        if(d.open){
          items.forEach(function(o){ if(o!==d) o.open=false; });
          setTimeout(function(){ try{ d.scrollIntoView({behavior:'smooth',block:'start'}); }catch(e){} }, 70);
        }
      });
    });
  });

  // reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target);}});},{threshold:.1,rootMargin:'0px 0px -6% 0px'});
    els.forEach(function(el){io.observe(el);});
  } else { els.forEach(function(el){el.classList.add('in');}); }

  // contact form (honest: validate, no fake delivery)
  var form=document.getElementById('enquiry');
  if(form){
    var status=form.querySelector('.formstatus');
    function setErr(id,msg){var e=document.getElementById('err-'+id);if(e)e.textContent=msg||'';}
    form.addEventListener('submit',function(ev){
      ev.preventDefault();
      var n=form.name.value.trim(), em=form.email.value.trim(), m=form.message.value.trim();
      var ok=true;
      setErr('name','');setErr('email','');setErr('message','');
      if(form.company && form.company.value){return;} // honeypot
      if(!n){setErr('name','Please add your name.');ok=false;}
      if(!em || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)){setErr('email','Please add a valid email address.');ok=false;}
      if(!m){setErr('message','Please add a short message.');ok=false;}
      if(!ok){return;}
      var endpoint=form.getAttribute('data-endpoint')||'';
      if(!endpoint){
        status.className='formstatus info show';
        status.textContent='This form is not connected to an inbox yet. For now please call or text +353 (89) 4036150, and the online enquiry form will be live when the site goes online.';
        return;
      }
      status.className='formstatus info show';status.textContent='Sending...';
      fetch(endpoint,{method:'POST',headers:{'Accept':'application/json'},body:new FormData(form)}).then(function(r){
        if(r.ok){form.reset();status.className='formstatus ok show';status.textContent='Thank you. Your message has been sent, and I will come back to you as soon as I can.';}
        else{status.className='formstatus info show';status.textContent='Something went wrong sending that. Please call or text +353 (89) 4036150 instead.';}
      }).catch(function(){status.className='formstatus info show';status.textContent='Something went wrong sending that. Please call or text +353 (89) 4036150 instead.';});
    });
  }

  // theme toggle
  var root=document.documentElement;
  document.querySelectorAll('[data-theme-toggle]').forEach(function(b){
    b.addEventListener('click',function(){
      var cur=root.getAttribute('data-theme'); var dark;
      if(cur){dark=cur==='dark';}else{dark=window.matchMedia&&window.matchMedia('(prefers-color-scheme: dark)').matches;}
      var next=dark?'light':'dark'; root.setAttribute('data-theme',next);
      try{localStorage.setItem('cove-theme',next);}catch(e){}
    });
  });
  try{var s=localStorage.getItem('cove-theme'); if(s==='dark'||s==='light')root.setAttribute('data-theme',s);}catch(e){}

  var y=document.getElementById('yr'); if(y)y.textContent=new Date().getFullYear();
})();
