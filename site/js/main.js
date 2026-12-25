const menuButton=document.querySelector(".menu-toggle");const nav=document.querySelector(".nav-links");if(menuButton&&nav){menuButton.addEventListener("click",()=>{const opened=nav.classList.toggle("open");menuButton.setAttribute("aria-expanded",String(opened));});nav.querySelectorAll("a").forEach(link=>link.addEventListener("click",()=>{nav.classList.remove("open");menuButton.setAttribute("aria-expanded","false");}));}
const dateField=document.querySelector('input[name="preferred_date"]');if(dateField){const now=new Date();const local=new Date(now.getTime()-now.getTimezoneOffset()*60000).toISOString().slice(0,10);dateField.min=local;}
document.querySelectorAll("[data-wa]").forEach(link=>{link.href="https://wa.me/919790850849?text="+encodeURIComponent("Hello M C S Physio Clinic, I would like to enquire about an appointment.");link.target="_blank";link.rel="noopener";});
/* Add a floating WhatsApp button on every page so visitors can contact the clinic while scrolling. */
if(!document.querySelector(".whatsapp-float")){const wa=document.createElement("a");wa.className="whatsapp-float";wa.href="https://wa.me/919790850849?text="+encodeURIComponent("Hello M C S Physio Clinic, I would like to enquire about an appointment.");wa.target="_blank";wa.rel="noopener";wa.setAttribute("aria-label","Chat with M C S Physio Clinic on WhatsApp");wa.innerHTML='<span class="wa-mark" aria-hidden="true">WA</span><span>WhatsApp</span>';document.body.appendChild(wa);}
/* Automatically move the Google review cards horizontally, with pause controls for accessibility. */
const reviewTrack=document.querySelector(".review-track");
if(reviewTrack){const cards=Array.from(reviewTrack.children);const reduceMotion=window.matchMedia("(prefers-reduced-motion: reduce)").matches;if(cards.length>1&&!reduceMotion){cards.forEach(card=>{const clone=card.cloneNode(true);clone.setAttribute("aria-hidden","true");clone.querySelectorAll("a,button,input,select,textarea").forEach(el=>el.setAttribute("tabindex","-1"));reviewTrack.appendChild(clone);});reviewTrack.classList.add("is-auto-scrolling");let paused=false;let frame=0;let last=0;const speed=24;const pause=()=>{paused=true;};const resume=()=>{paused=false;};reviewTrack.addEventListener("mouseenter",pause);reviewTrack.addEventListener("mouseleave",resume);reviewTrack.addEventListener("focusin",pause);reviewTrack.addEventListener("focusout",resume);reviewTrack.addEventListener("touchstart",pause,{passive:true});reviewTrack.addEventListener("touchend",()=>{window.setTimeout(resume,1800);},{passive:true});const tick=now=>{if(!last)last=now;const delta=Math.min(now-last,50);last=now;if(!paused){reviewTrack.scrollLeft+=speed*delta/1000;const loopPoint=reviewTrack.scrollWidth/2;if(reviewTrack.scrollLeft>=loopPoint){reviewTrack.scrollLeft-=loopPoint;}}frame=requestAnimationFrame(tick);};frame=requestAnimationFrame(tick);window.addEventListener("pagehide",()=>cancelAnimationFrame(frame),{once:true});}}

/* Send appointment requests through WhatsApp on Cloudflare (no Netlify Forms dependency). */
const appointmentForm=document.querySelector('form[name="appointment"]');
if(appointmentForm){appointmentForm.addEventListener("submit",event=>{event.preventDefault();if(!appointmentForm.reportValidity())return;const value=name=>{const field=appointmentForm.elements.namedItem(name);return field&&field.value.trim()?field.value.trim():"Not specified";};const message=[
"Hello M C S Physio Clinic, I would like to request an appointment.",
"",
"Name: "+value("name"),
"Mobile: "+value("phone"),
"Preferred date: "+value("preferred_date"),
"Preferred time: "+value("preferred_time"),
"Patient type: "+value("patient_type"),
"Main concern: "+value("concern"),
"Additional message: "+value("message"),
"",
"Please contact me to confirm the appointment."
].join("\n");const url="https://wa.me/919790850849?text="+encodeURIComponent(message);window.open(url,"_blank","noopener,noreferrer");});}


/* Premium, restrained scroll-reveal motion; gracefully disabled for reduced-motion users. */
(()=>{const reduce=window.matchMedia("(prefers-reduced-motion: reduce)").matches;if(reduce||!("IntersectionObserver" in window))return;const targets=document.querySelectorAll(".section-head,.card,.profile-panel,.highlight,.review-card,.area-group,.form-card,.info-panel,.about-photo");if(!targets.length)return;document.documentElement.classList.add("js-reveal-ready");targets.forEach((el,index)=>{el.classList.add("reveal-on-scroll");if(el.classList.contains("card"))el.classList.add("reveal-delay-"+(index%4));});const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add("is-visible");observer.unobserve(entry.target);}});},{threshold:.12,rootMargin:"0px 0px -35px 0px"});targets.forEach(el=>observer.observe(el));})();
