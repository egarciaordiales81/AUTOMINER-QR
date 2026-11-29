document.addEventListener("DOMContentLoaded",()=>{
  const form=document.getElementById("quizForm");
  if(!form) return;
  const result=document.getElementById("quizResult");
  const reset=document.getElementById("quizReset");
  form.addEventListener("submit",e=>{
    e.preventDefault();
    const fields=[...form.querySelectorAll("fieldset[data-answer]")];
    let answered=0,score=0;
    fields.forEach(fs=>{
      fs.classList.remove("quiz-correct","quiz-incorrect");
      const prior=fs.querySelector(".quiz-feedback"); if(prior) prior.remove();
      const chosen=fs.querySelector('input[type="radio"]:checked');
      const correct=fs.dataset.answer;
      if(chosen) answered++;
      const correctInput=fs.querySelector(`input[value="${correct}"]`);
      const correctText=correctInput ? correctInput.closest("label").textContent.trim() : "";
      const fb=document.createElement("div"); fb.className="quiz-feedback";
      if(!chosen){ fb.textContent="Sin responder."; }
      else if(chosen.value===correct){ score++; fs.classList.add("quiz-correct"); fb.textContent="Correcto."; }
      else { fs.classList.add("quiz-incorrect"); fb.textContent=`Incorrecto. Respuesta correcta: ${correctText}`; }
      fs.appendChild(fb);
    });
    if(answered<6){ result.innerHTML=`<strong>Has respondido ${answered}/6.</strong><br>Completa las seis preguntas para obtener la puntuación final.`; return; }
    const pct=Math.round(score/6*100);
    const msg=score===6?"Dominio excelente de la ficha.":score>=5?"Muy buen dominio. Revisa solo los conceptos dudosos.":score>=4?"Buen nivel. Conviene repasar las respuestas incorrectas.":"Conviene repasar la ficha antes de repetir el cuestionario.";
    result.innerHTML=`<strong>Resultado: ${score}/6 · ${pct}%</strong><br>${msg}`;
    result.scrollIntoView({behavior:"smooth",block:"nearest"});
  });
  if(reset) reset.addEventListener("click",()=>{
    form.reset();
    form.querySelectorAll("fieldset").forEach(fs=>{fs.classList.remove("quiz-correct","quiz-incorrect"); const fb=fs.querySelector(".quiz-feedback"); if(fb) fb.remove();});
    result.textContent="";
  });
});
