
// الكود الأصلي للشمس والقمر
const body = document.body;
const sky = document.getElementById("sky");
const sun = document.getElementById("sun");
const moon = document.getElementById("moon");
const stars = document.getElementById("stars");
const toggle = document.getElementById("toggle-animation");

toggle.addEventListener("click", ()=> body.classList.toggle("pause"));

// توليد النجوم
function createStars(count=150){
  stars.innerHTML = "";
  for(let i=0;i<count;i++){
    const s=document.createElement("div");
    s.className="star";
    s.style.left = Math.random()*100 + "%";
    s.style.top = Math.random()*90 + "%";
    s.style.width = s.style.height = 1+Math.random()*3+"px";
    s.style.animationDelay = Math.random()*3+"s";
    s.style.animationDuration = 2+Math.random()*4+"s";
    stars.appendChild(s);
  }
}

createStars(150);

function clamp(v,a,b){ return Math.max(a,Math.min(v,b)); }
function smoothstep(a,b,x){
  x = clamp((x - a)/(b - a),0,1);
  return x*x*(3-2*x);
}

function startCycle(){
  const cycleDuration = 25000;
  let startTime = Date.now();

  function animate(){
    if(body.classList.contains("pause")) { requestAnimationFrame(animate); return; }

    const elapsed = (Date.now() - startTime) % cycleDuration;
    const progress = elapsed / cycleDuration; // 0..1

    // حركة القمر (ليل) يبدأ أولًا
    if(progress >= 0 && progress <= 0.5){
      const moonProgress = progress / 0.5;
      const moonLeft = 10 + moonProgress*80;
      const moonTop = 65 - 30*Math.sin(moonProgress*Math.PI);
      moon.style.left = moonLeft+"%";
      moon.style.top = moonTop+"%";
    }

    // ظهور واختفاء القمر
    if(progress >= 0 && progress <= 0.1){
      moon.style.opacity = smoothstep(0,0.1,progress);
    } else if(progress > 0.45 && progress <= 0.5){
      moon.style.opacity = 1 - smoothstep(0.45,0.5,progress);
    } else if(progress < 0 || progress > 0.5){
      moon.style.opacity = 0;
    }

    // النجوم تظهر أثناء الليل (القمر)
    if(progress >= 0 && progress <= 0.5){
      stars.style.opacity = 1;
    } else if(progress > 0.5 && progress < 0.55){
      stars.style.opacity = 1 - smoothstep(0.5,0.55,progress);
    } else {
      stars.style.opacity = 0;
    }

    // حركة الشمس (نهار) بعد القمر
    if(progress >= 0.45 && progress <= 0.95){
      const sunProgress = (progress - 0.45)/0.5;
      const sunLeft = sunProgress*100;
      const sunTop = 55 - 30*Math.sin(sunProgress*Math.PI);
      sun.style.left = sunLeft+"%";
      sun.style.top = sunTop+"%";
    }

    // ظهور واختفاء الشمس
    if(progress >= 0.45 && progress <= 0.55){
      sun.style.opacity = smoothstep(0.45,0.55,progress);
    } else if(progress > 0.95){
      sun.style.opacity = 1 - smoothstep(0.95,1,progress);
    } else if(progress < 0.45){
      sun.style.opacity = 0;
    }

    // كود قائمة الجوال
const mobileNavToggle = document.getElementById('mobileNavToggle');
const mobileNav = document.getElementById('mobileNav');

if (mobileNavToggle && mobileNav) {
    mobileNavToggle.addEventListener('click', (e) => {
        e.stopPropagation();
        mobileNav.classList.toggle('active');
    });

    // إغلاق القائمة عند النقر خارجها
    document.addEventListener('click', (e) => {
        if (!mobileNav.contains(e.target)) {
            mobileNav.classList.remove('active');
        }
    });
}
    // انتقال لون السماء
    const dayColor = [135,206,235]; // نهار
    const nightColor = [10,18,28];  // ليل
    const lightFactor = progress < 0.5 ? 0 : Math.sin((progress-0.5)*Math.PI); 
    const r = dayColor[0]*lightFactor + nightColor[0]*(1-lightFactor);
    const g = dayColor[1]*lightFactor + nightColor[1]*(1-lightFactor);
    const b = dayColor[2]*lightFactor + nightColor[2]*(1-lightFactor);
    sky.style.background = `rgb(${r},${g},${b})`;

    requestAnimationFrame(animate);
  }
  animate();
}

startCycle();
