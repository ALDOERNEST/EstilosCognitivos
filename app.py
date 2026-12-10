import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Estilos Cognitivos y Auditoría de Sesgos",
    layout="wide",
)

html_code = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@4/dist/email.min.js"></script>
<script>
  const EMAILJS_PUBLIC_KEY = "JZmWccvO7or40RH-Y";
  const EMAILJS_SERVICE_ID = "service_e9y15vq";
  const EMAILJS_TEMPLATE_ID = "template_7mkdxqj";

  emailjs.init({ publicKey: EMAILJS_PUBLIC_KEY });
</script>
<style>
  :root {
    --kahoot-purple: #46178f;
    --kahoot-purple-dark: #2c0b5e;
    --kahoot-red: #e21b3c;
    --kahoot-blue: #1368ce;
    --kahoot-amber: #d89e00;
    --kahoot-green: #26890c;
  }

  body {
    font-family: 'Montserrat', 'Segoe UI', Arial, sans-serif;
    background: radial-gradient(circle at top, #6323c7 0%, var(--kahoot-purple) 55%, var(--kahoot-purple-dark) 100%);
    color: #1f2937;
    margin: 0;
    padding: 20px;
    min-height: 100vh;
  }

  .card {
    max-width: 860px;
    margin: 0 auto;
    background: #f2f2f2;
    border-radius: 16px;
    padding: 24px;
    box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
    border: 3px solid rgba(255, 255, 255, 0.25);
  }

  .kahoot-banner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    background: var(--kahoot-purple);
    color: #ffffff;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 18px;
    box-shadow: 0 5px 0 var(--kahoot-purple-dark);
  }

  .banner-text { flex: 1; }
  .banner-art { width: 88px; height: 88px; flex-shrink: 0; }

  .kahoot-tag {
    display: inline-block;
    background: #ffdd33;
    color: #1f1f1f;
    font-weight: 800;
    font-size: 11px;
    letter-spacing: 0.8px;
    text-transform: uppercase;
    padding: 4px 10px;
    border-radius: 999px;
    margin-bottom: 8px;
  }

  h1 { margin: 0; font-size: 22px; font-weight: 800; color: #ffffff; }
  .subtitle { color: #e9d8fd; margin: 6px 0 0 0; font-size: 14px; }

  .progress-header {
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 800;
    color: var(--kahoot-purple);
    margin-bottom: 6px;
  }

  .progress-bar-bg {
    width: 100%;
    height: 12px;
    background: #dcd6e8;
    border-radius: 999px;
    overflow: hidden;
    margin-bottom: 20px;
    border: 2px solid #c7bddb;
  }

  .progress-bar-fill {
    height: 100%;
    background: linear-gradient(90deg, #26890c, #66bf39);
    width: 20%;
    transition: width 0.3s ease;
  }

  .user-box {
    background: #ffffff;
    border-radius: 12px;
    padding: 16px 18px;
    margin-bottom: 18px;
    box-shadow: 0 4px 0 #d4d4d8;
  }

  .field { margin-bottom: 12px; }
  .field:last-child { margin-bottom: 0; }
  label.title { font-weight: 700; display: block; margin-bottom: 6px; color: #1f2937; font-size: 14px; }

  input[type="text"], input[type="email"] {
    width: 100%;
    padding: 10px 12px;
    border: 2px solid #d1d5db;
    border-radius: 8px;
    box-sizing: border-box;
    font-size: 14px;
    font-family: inherit;
  }

  input[type="text"]:focus, input[type="email"]:focus {
    outline: none;
    border-color: var(--kahoot-purple);
  }

  .q-block {
    background: #ffffff;
    border-radius: 12px;
    padding: 18px;
    margin-bottom: 16px;
    box-shadow: 0 5px 0 #d4d4d8;
  }

  .q-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    margin-bottom: 14px;
  }

  .q-text { font-weight: 800; font-size: 16px; color: #111827; line-height: 1.4; flex: 1; }

  .q-visual {
    width: 68px;
    height: 52px;
    flex-shrink: 0;
    border-radius: 8px;
    background: #f5f3ff;
    border: 2px solid #ddd6fe;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 4px;
  }

  .options-grid { display: flex; flex-direction: column; gap: 10px; }

  .opt {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px 14px;
    border-radius: 8px;
    color: #ffffff;
    font-weight: 700;
    font-size: 14px;
    cursor: pointer;
    transition: transform 0.12s ease, filter 0.15s ease;
    user-select: none;
  }

  .opt:hover { transform: translateY(-2px); filter: brightness(1.06); }
  .opt.opt-a { background: var(--kahoot-red); box-shadow: 0 4px 0 #a81029; }
  .opt.opt-b { background: var(--kahoot-blue); box-shadow: 0 4px 0 #0b4994; }
  .opt.opt-c { background: var(--kahoot-amber); box-shadow: 0 4px 0 #9c7100; }

  .opt.selected { outline: 4px solid #111827; transform: scale(1.01); }
  .opt input[type="radio"] { display: none; }

  .letter-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 28px;
    height: 28px;
    border-radius: 6px;
    background: rgba(0, 0, 0, 0.22);
    color: #ffffff;
    font-weight: 900;
    font-size: 15px;
    flex-shrink: 0;
  }

  .opt-text { line-height: 1.35; }

  .nav-buttons {
    display: flex;
    justify-content: space-between;
    gap: 12px;
    margin-top: 20px;
  }

  button {
    border: none;
    padding: 12px 22px;
    border-radius: 8px;
    font-size: 15px;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    transition: transform 0.1s ease, filter 0.15s ease;
  }

  button:hover:not(:disabled) { filter: brightness(1.05); transform: translateY(-1px); }
  button:active:not(:disabled) { transform: translateY(2px); }

  #nextBtn, #submitBtn {
    background: var(--kahoot-green);
    color: #ffffff;
    box-shadow: 0 4px 0 #185c06;
    margin-left: auto;
  }

  button.secondary {
    background: #4b5563;
    color: #ffffff;
    box-shadow: 0 4px 0 #2d3440;
  }

  button:disabled { background: #9ca3af; box-shadow: 0 4px 0 #6b7280; cursor: not-allowed; }

  .error {
    color: #ffffff;
    background: var(--kahoot-red);
    box-shadow: 0 4px 0 #a81029;
    padding: 12px 16px;
    border-radius: 8px;
    margin-top: 12px;
    font-weight: 700;
    display: none;
  }

  /* ==================== DASHBOARD DE RESULTADOS ==================== */
  #resultBox {
    margin-top: 24px;
    display: none;
  }

  .dash-hero {
    background: linear-gradient(135deg, #2c0b5e 0%, #46178f 100%);
    color: #ffffff;
    border-radius: 14px;
    padding: 22px;
    box-shadow: 0 6px 0 #1c0540;
    margin-bottom: 18px;
  }

  .dash-hero-top {
    display: flex;
    align-items: center;
    gap: 16px;
    margin-bottom: 14px;
  }

  .dash-hero h2 {
    margin: 4px 0 0 0;
    font-size: 24px;
    color: #ffdd33;
  }

  .dash-pill {
    display: inline-block;
    background: rgba(255,255,255,0.16);
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 11px;
    font-weight: 800;
    text-transform: uppercase;
    letter-spacing: 0.7px;
  }

  .bias-cards {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-top: 12px;
  }

  .bias-item {
    background: rgba(255,255,255,0.1);
    border: 1px solid rgba(255,255,255,0.18);
    border-radius: 10px;
    padding: 12px 14px;
    font-size: 13px;
    line-height: 1.45;
  }

  .bias-item strong {
    display: block;
    color: #ffdd33;
    margin-bottom: 4px;
    font-size: 12px;
    text-transform: uppercase;
  }

  .dash-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 16px;
    margin-bottom: 18px;
  }

  .dash-panel {
    background: #ffffff;
    border-radius: 14px;
    padding: 18px;
    box-shadow: 0 5px 0 #d4d4d8;
    border: 1px solid #e5e7eb;
  }

  .dash-panel h3 {
    margin: 0 0 4px 0;
    font-size: 16px;
    color: var(--kahoot-purple);
  }

  .dash-panel .panel-sub {
    font-size: 12px;
    color: #6b7280;
    margin: 0 0 14px 0;
  }

  /* Barras personales */
  .bar-row { margin-bottom: 12px; }
  .bar-row:last-child { margin-bottom: 0; }
  .bar-meta {
    display: flex;
    justify-content: space-between;
    font-size: 13px;
    font-weight: 800;
    margin-bottom: 5px;
  }
  .bar-track {
    width: 100%;
    height: 14px;
    background: #e5e7eb;
    border-radius: 999px;
    overflow: hidden;
  }
  .bar-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 0.6s ease;
  }
  .fill-a { background: var(--kahoot-red); }
  .fill-i { background: var(--kahoot-blue); }
  .fill-s { background: var(--kahoot-amber); }

  /* Gráfico comparativo agrupado */
  .legend-row {
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 14px;
    font-size: 11px;
    font-weight: 800;
  }
  .legend-item { display: flex; align-items: center; gap: 5px; }
  .dot { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }

  .comp-group { margin-bottom: 14px; }
  .comp-group:last-child { margin-bottom: 0; }
  .comp-title { font-size: 13px; font-weight: 800; color: #111827; margin-bottom: 6px; }

  .mini-bar-wrap {
    display: flex;
    align-items: center;
    gap: 8px;
    margin-bottom: 4px;
    font-size: 11px;
    font-weight: 700;
  }
  .mini-label { width: 64px; color: #4b5563; flex-shrink: 0; }
  .mini-track {
    flex: 1;
    height: 9px;
    background: #f3f4f6;
    border-radius: 999px;
    overflow: hidden;
  }
  .mini-fill { height: 100%; border-radius: 999px; }
  .mini-val { width: 32px; text-align: right; color: #111827; font-weight: 800; }

  .insight-box {
    background: #fefce8;
    border: 2px solid #fde047;
    border-radius: 12px;
    padding: 14px 16px;
    font-size: 13px;
    color: #713f12;
    margin-bottom: 16px;
    line-height: 1.45;
  }

  .footnote {
    font-size: 11px;
    color: #6b7280;
    margin-top: 10px;
    line-height: 1.35;
  }

  .status-msg {
    font-weight: 700;
    margin: 12px 0 0 0;
    padding: 12px 14px;
    border-radius: 10px;
    background: #ffffff;
    border-left: 5px solid var(--kahoot-blue);
    box-shadow: 0 3px 0 #d4d4d8;
    font-size: 13px;
  }

  @media (max-width: 680px) {
    .kahoot-banner { flex-direction: column; text-align: center; }
    .q-header { flex-direction: column; align-items: flex-start; }
    .bias-cards, .dash-grid { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>
<div class="card">
  <div class="kahoot-banner">
    <div class="banner-text">
      <span class="kahoot-tag">Modo Desafío · 5 Rondas de 2 Preguntas (10 total)</span>
      <h1>Estilos Cognitivos y Auditoría de Sesgos</h1>
      <p class="subtitle">Responde las 10 preguntas y desbloquea tu dashboard comparativo (Tú vs. Mundo vs. Latinoamérica).</p>
    </div>
    <svg class="banner-art" viewBox="0 0 100 100" aria-hidden="true">
      <rect x="8" y="8" width="84" height="84" rx="20" fill="#2c0b5e" stroke="#ffdd33" stroke-width="3"/>
      <circle cx="50" cy="44" r="20" fill="#ffdd33"/>
      <circle cx="43" cy="42" r="3" fill="#2c0b5e"/>
      <circle cx="57" cy="42" r="3" fill="#2c0b5e"/>
      <path d="M41 51 Q50 59 59 51" stroke="#2c0b5e" stroke-width="3" fill="none" stroke-linecap="round"/>
      <rect x="24" y="70" width="14" height="10" rx="3" fill="#e21b3c"/>
      <rect x="43" y="70" width="14" height="10" rx="3" fill="#1368ce"/>
      <rect x="62" y="70" width="14" height="10" rx="3" fill="#26890c"/>
    </svg>
  </div>

  <div class="progress-header">
    <span id="pageLabel">Ronda 1 de 5</span>
    <span id="percentLabel">20%</span>
  </div>
  <div class="progress-bar-bg">
    <div id="progressFill" class="progress-bar-fill"></div>
  </div>

  <div class="user-box" id="userInfoSection">
    <div class="field">
      <label class="title" for="userName">Nombre o apodo (opcional)</label>
      <input type="text" id="userName" placeholder="Ej. Aldo Ernesto" />
    </div>
    <div class="field">
      <label class="title" for="userEmail">Correo electrónico *</label>
      <input type="email" id="userEmail" placeholder="correo@ejemplo.com" required />
    </div>
  </div>

  <div id="questionsContainer"></div>

  <div id="errorBox" class="error"></div>

  <div class="nav-buttons" id="navControls">
    <button type="button" class="secondary" id="prevBtn" onclick="prevPage()">← Anterior</button>
    <button type="button" id="nextBtn" onclick="nextPage()">Siguiente ronda →</button>
    <button type="button" id="submitBtn" onclick="evaluateQuiz()" style="display:none;">¡Ver Dashboard y enviar correo!</button>
  </div>

  <div id="resultBox"></div>
</div>

<script>
const DISPLAY_LETTERS = ["a", "b", "c"];
const TILE_CLASSES = ["opt-a", "opt-b", "opt-c"];

// Benchmarks referenciales (%) por región
const BENCHMARKS = {
  world: { A: 42, I: 33, S: 25 },
  latam: { A: 28, I: 30, S: 42 }
};

const VISUALS = {
  metrics: `<svg width="48" height="38" viewBox="0 0 48 38"><rect x="4" y="20" width="8" height="14" rx="2" fill="#1368ce"/><rect x="16" y="12" width="8" height="22" rx="2" fill="#26890c"/><rect x="28" y="6" width="8" height="28" rx="2" fill="#46178f"/><path d="M6 14 L20 7 L34 3" stroke="#e21b3c" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>`,
  lens: `<svg width="48" height="38" viewBox="0 0 48 38"><circle cx="20" cy="17" r="10" fill="#dbeafe" stroke="#1368ce" stroke-width="3"/><line x1="28" y1="25" x2="39" y2="34" stroke="#46178f" stroke-width="3.5" stroke-linecap="round"/></svg>`,
  network: `<svg width="48" height="38" viewBox="0 0 48 38"><circle cx="12" cy="12" r="5" fill="#e21b3c"/><circle cx="36" cy="12" r="5" fill="#d89e00"/><circle cx="24" cy="29" r="6" fill="#46178f"/><line x1="16" y1="15" x2="20" y2="24" stroke="#6b7280" stroke-width="2.5"/><line x1="32" y1="15" x2="28" y2="24" stroke="#6b7280" stroke-width="2.5"/></svg>`,
  pause: `<svg width="48" height="38" viewBox="0 0 48 38"><circle cx="24" cy="19" r="14" fill="#fef3c7" stroke="#d89e00" stroke-width="3"/><rect x="19" y="13" width="3.5" height="12" rx="1.5" fill="#2c0b5e"/><rect x="25.5" y="13" width="3.5" height="12" rx="1.5" fill="#2c0b5e"/></svg>`
};

const QUESTIONS = [
  ["1. Ante un problema complejo en un proyecto, ¿qué sueles hacer primero?", "metrics",
    ["A", "Revisar métricas, tablas o registros históricos disponibles."],
    ["I", "Preguntar quién originó la información y qué tan confiable es la fuente."],
    ["S", "Buscar patrones o similitudes con otras situaciones que ya has visto."]
  ],
  ["2. Cuando un informe contradice tu expectativa inicial, ¿cuál es tu reacción más habitual?", "lens",
    ["A", "Buscar más datos o segmentar las cifras para ver qué está pasando."],
    ["I", "Cuestionar la metodología, el muestreo o la autoridad de quien firma el informe."],
    ["S", "Conectar el hallazgo con otros cambios recientes del entorno para darle sentido."]
  ],
  ["3. ¿Qué tipo de argumento te convence más al inicio de una discusión?", "metrics",
    ["A", "Un gráfico claro, un indicador o evidencia cuantitativa."],
    ["I", "Una referencia verificable, una normativa o el criterio de un referente sólido."],
    ["S", "Una narrativa coherente que une piezas dispersas en una visión global."]
  ],
  ["4. En una reunión de trabajo, ¿qué rol tiendes a asumir de forma natural?", "network",
    ["A", "El que ordena los números y pide precisión en los hechos."],
    ["I", "El que revisa el origen de lo dicho y detecta cabos sueltos o inconsistencias."],
    ["S", "El que ve el panorama completo y vincula ideas de distintas áreas."]
  ],
  ["5. ¿Qué riesgo sientes que te ocurre con mayor frecuencia sin darte cuenta?", "pause",
    ["A", "Creer que tener muchos datos garantiza neutralidad absoluta."],
    ["I", "Desconfiar en exceso o aceptar algo solo porque viene de una fuente respetada."],
    ["S", "Ver una relación causa-efecto donde solo hubo coincidencia."]
  ],
  ["6. ¿Cómo prefieres documentar o explicar una idea?", "network",
    ["A", "Con cuadros, criterios medibles y comparativas concretas."],
    ["I", "Citando procedencias, supuestos y límites de lo afirmado."],
    ["S", "Con analogías, mapas de relación y una historia integradora."]
  ],
  ["7. ¿Qué frase se parece más a tu forma de pensar bajo presión?", "lens",
    ["A", "'Déjame ver los números antes de opinar.'"],
    ["I", "'Verifiquemos de dónde sale esto antes de darlo por bueno.'"],
    ["S", "'Mira cómo todo esto se conecta con lo que está pasando.'"]
  ],
  ["8. Al aprender una herramienta o tema nuevo, ¿qué haces primero?", "metrics",
    ["A", "Probar ejemplos y medir resultados concretos."],
    ["I", "Revisar documentación oficial y fuentes confiables."],
    ["S", "Relacionar sus conceptos con marcos o herramientas que ya domino."]
  ],
  ["9. ¿Cómo defines una buena 'pausa mental' o auditoría de tu propio juicio?", "pause",
    ["A", "Preguntarme qué datos estoy ignorando porque confirman lo que ya pienso."],
    ["I", "Preguntarme si estoy dudando por hábito o creyendo por prestigio de la fuente."],
    ["S", "Preguntarme si esa conexión es real o solo una coincidencia conveniente."]
  ],
  ["10. En tu día a día, ¿cuál es tu mayor fortaleza y a la vez tu punto ciego?", "lens",
    ["A", "Precisión analítica; riesgo de ilusión de objetividad o sesgo de confirmación."],
    ["I", "Rigurosidad con las fuentes; riesgo de escepticismo excesivo o sesgo de autoridad."],
    ["S", "Visión integradora; riesgo de falsa causalidad o sesgo de coincidencia."]
  ]
];

const PROFILES = {
  A: {
    name: "Analista",
    bias: "Sesgo de confirmación e ilusión de objetividad.",
    mitigation: "Auditoría mental de datos: busca evidencia que refute tu hipótesis y revisa si elegiste las métricas a conveniencia.",
    latamInsight: "En Latinoamérica predominan los perfiles Sintetizadores (42%), mientras que a nivel global lidera el perfil Analista (42%). Tu enfoque analítico aporta un contrapeso clave basado en evidencia cuantitativa dentro de equipos regionales."
  },
  I: {
    name: "Investigador",
    bias: "Escepticismo desmedido o sesgo de autoridad.",
    mitigation: "Auditoría mental de fuentes: separa el prestigio o cargo del emisor de la prueba real.",
    latamInsight: "Tanto en Latinoamérica (30%) como en el mundo (33%), el perfil Investigador representa aproximadamente un tercio de los profesionales: eres el filtro crítico que valida fuentes y evita errores por confianza ciega."
  },
  S: {
    name: "Sintetizador",
    bias: "Falsa causalidad o sesgo de coincidencia.",
    mitigation: "Auditoría mental de conexiones: trata cada vínculo como una hipótesis por probar antes de actuar.",
    latamInsight: "Tu perfil Sintetizador coincide con la tendencia predominante en Latinoamérica (42% frente a 25% global), destacándote por conectar contextos y personas; tu mayor ventaja competitiva está en validar tus hipótesis con datos duros."
  }
};

const QUESTIONS_PER_PAGE = 2;
const TOTAL_PAGES = Math.ceil(QUESTIONS.length / QUESTIONS_PER_PAGE);
let currentPage = 1;
const userAnswers = {};

function renderPage() {
  document.getElementById("errorBox").style.display = "none";

  const pct = Math.round((currentPage / TOTAL_PAGES) * 100);
  document.getElementById("pageLabel").textContent = `Ronda ${currentPage} de ${TOTAL_PAGES}`;
  document.getElementById("percentLabel").textContent = `${pct}%`;
  document.getElementById("progressFill").style.width = `${pct}%`;

  document.getElementById("userInfoSection").style.display = (currentPage === 1) ? "block" : "none";

  const qContainer = document.getElementById("questionsContainer");
  qContainer.innerHTML = "";

  const startIdx = (currentPage - 1) * QUESTIONS_PER_PAGE;
  const endIdx = Math.min(startIdx + QUESTIONS_PER_PAGE, QUESTIONS.length);

  for (let idx = startIdx; idx < endIdx; idx++) {
    const q = QUESTIONS[idx];
    const qNum = idx + 1;
    const visualKey = q[1];
    const svgIcon = VISUALS[visualKey] || VISUALS.lens;

    const div = document.createElement("div");
    div.className = "q-block";

    let optsHtml = `
      <div class="q-header">
        <div class="q-text">${q[0]}</div>
        <div class="q-visual" aria-hidden="true">${svgIcon}</div>
      </div>
      <div class="options-grid" id="opts_q${qNum}">`;

    for (let i = 2; i < q.length; i++) {
      const profileCode = q[i][0];
      const text = q[i][1];
      const displayLetter = DISPLAY_LETTERS[i - 2];
      const tileClass = TILE_CLASSES[i - 2];
      const isSelected = (userAnswers[qNum] === profileCode);
      const checkedAttr = isSelected ? "checked" : "";
      const selectedClass = isSelected ? "selected" : "";

      optsHtml += `
        <label class="opt ${tileClass} ${selectedClass}" onclick="selectOption(${qNum}, '${profileCode}', this)">
          <input type="radio" name="q${qNum}" value="${profileCode}" ${checkedAttr} />
          <span class="letter-badge">${displayLetter}</span>
          <span class="opt-text">${text}</span>
        </label>`;
    }
    optsHtml += `</div>`;
    div.innerHTML = optsHtml;
    qContainer.appendChild(div);
  }

  document.getElementById("prevBtn").disabled = (currentPage === 1);
  if (currentPage < TOTAL_PAGES) {
    document.getElementById("nextBtn").style.display = "inline-block";
    document.getElementById("submitBtn").style.display = "none";
  } else {
    document.getElementById("nextBtn").style.display = "none";
    document.getElementById("submitBtn").style.display = "inline-block";
  }
}

function selectOption(qNum, profileCode, labelEl) {
  userAnswers[qNum] = profileCode;
  const radio = labelEl.querySelector('input[type="radio"]');
  if (radio) radio.checked = true;

  const group = document.getElementById(`opts_q${qNum}`);
  if (group) {
    group.querySelectorAll(".opt").forEach(el => el.classList.remove("selected"));
  }
  labelEl.classList.add("selected");
}

function validateCurrentPage() {
  const errorBox = document.getElementById("errorBox");
  errorBox.style.display = "none";

  if (currentPage === 1) {
    const email = document.getElementById("userEmail").value.trim();
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!email || !emailRegex.test(email)) {
      errorBox.textContent = "Por favor, ingresa un correo electrónico válido antes de continuar.";
      errorBox.style.display = "block";
      return false;
    }
  }

  const startIdx = (currentPage - 1) * QUESTIONS_PER_PAGE;
  const endIdx = Math.min(startIdx + QUESTIONS_PER_PAGE, QUESTIONS.length);
  let missing = 0;

  for (let idx = startIdx; idx < endIdx; idx++) {
    const qNum = idx + 1;
    if (!userAnswers[qNum]) {
      missing++;
    }
  }

  if (missing > 0) {
    errorBox.textContent = `Te faltan ${missing} pregunta(s) por responder en esta ronda.`;
    errorBox.style.display = "block";
    return false;
  }

  return true;
}

function nextPage() {
  if (!validateCurrentPage()) return;
  if (currentPage < TOTAL_PAGES) {
    currentPage++;
    renderPage();
  }
}

function prevPage() {
  if (currentPage > 1) {
    currentPage--;
    renderPage();
  }
}

function buildComparisonGroup(label, userPct, worldPct, latamPct) {
  return `
    <div class="comp-group">
      <div class="comp-title">${label}</div>
      <div class="mini-bar-wrap">
        <span class="mini-label">Tú</span>
        <div class="mini-track"><div class="mini-fill" style="width:${userPct}%; background:#46178f;"></div></div>
        <span class="mini-val">${userPct}%</span>
      </div>
      <div class="mini-bar-wrap">
        <span class="mini-label">Mundo</span>
        <div class="mini-track"><div class="mini-fill" style="width:${worldPct}%; background:#1368ce;"></div></div>
        <span class="mini-val">${worldPct}%</span>
      </div>
      <div class="mini-bar-wrap">
        <span class="mini-label">Latam</span>
        <div class="mini-track"><div class="mini-fill" style="width:${latamPct}%; background:#26890c;"></div></div>
        <span class="mini-val">${latamPct}%</span>
      </div>
    </div>
  `;
}

async function evaluateQuiz() {
  if (!validateCurrentPage()) return;

  const resultBox = document.getElementById("resultBox");
  const submitBtn = document.getElementById("submitBtn");
  const prevBtn = document.getElementById("prevBtn");

  const name = document.getElementById("userName").value.trim() || "Participante";
  const email = document.getElementById("userEmail").value.trim();

  const scores = { A: 0, I: 0, S: 0 };
  for (let i = 1; i <= QUESTIONS.length; i++) {
    scores[userAnswers[i]]++;
  }

  const pctA = Math.round((scores.A / QUESTIONS.length) * 100);
  const pctI = Math.round((scores.I / QUESTIONS.length) * 100);
  const pctS = Math.round((scores.S / QUESTIONS.length) * 100);

  const topCode = Object.keys(scores).reduce((a, b) => scores[a] >= scores[b] ? a : b);
  const prof = PROFILES[topCode];

  const summary = [
    `Nombre: ${name}`,
    `Puntajes -> Analista: ${scores.A}/10 (${pctA}%) | Investigador: ${scores.I}/10 (${pctI}%) | Sintetizador: ${scores.S}/10 (${pctS}%)`,
    `Perfil predominante: ${prof.name}`,
    `Sesgo principal: ${prof.bias}`,
    `Estrategia de mitigación: ${prof.mitigation}`,
    `Comparativa Regional: ${prof.latamInsight}`
  ].join("\n");

  resultBox.innerHTML = `
    <div class="dash-hero">
      <div class="dash-hero-top">
        <svg width="64" height="64" viewBox="0 0 72 72" aria-hidden="true">
          <circle cx="36" cy="36" r="32" fill="#ffdd33"/>
          <polygon points="36,14 42,27 56,29 46,39 48,53 36,46 24,53 26,39 16,29 30,27" fill="#2c0b5e"/>
        </svg>
        <div>
          <span class="dash-pill">Diagnóstico de ${name} · ${scores[topCode]}/10 pts</span>
          <h2>Perfil Predominante: ${prof.name}</h2>
        </div>
      </div>
      <div class="bias-cards">
        <div class="bias-item">
          <strong>⚠️ Sesgo Principal Detectado</strong>
          ${prof.bias}
        </div>
        <div class="bias-item">
          <strong>🛡️ Auditoría / Mitigación</strong>
          ${prof.mitigation}
        </div>
      </div>
    </div>

    <div class="dash-grid">
      <div class="dash-panel">
        <h3>📊 Tu Distribución Cognitiva</h3>
        <p class="panel-sub">Porcentaje de respuestas por cada estilo (Total: 10 preguntas)</p>

        <div class="bar-row">
          <div class="bar-meta"><span>a) Analista (Datos y métricas)</span><span>${scores.A}/10 (${pctA}%)</span></div>
          <div class="bar-track"><div class="bar-fill fill-a" style="width:${pctA}%"></div></div>
        </div>

        <div class="bar-row">
          <div class="bar-meta"><span>b) Investigador (Fuentes y rigor)</span><span>${scores.I}/10 (${pctI}%)</span></div>
          <div class="bar-track"><div class="bar-fill fill-i" style="width:${pctI}%"></div></div>
        </div>

        <div class="bar-row">
          <div class="bar-meta"><span>c) Sintetizador (Patrones y visión global)</span><span>${scores.S}/10 (${pctS}%)</span></div>
          <div class="bar-track"><div class="bar-fill fill-s" style="width:${pctS}%"></div></div>
        </div>
      </div>

      <div class="dash-panel">
        <h3>🌎 Comparativa: Tú vs. Mundo vs. Latam</h3>
        <p class="panel-sub">Prevalencia estimada de estilos en equipos profesionales</p>
        <div class="legend-row">
          <span class="legend-item"><i class="dot" style="background:#46178f"></i> Tú</span>
          <span class="legend-item"><i class="dot" style="background:#1368ce"></i> Mundo (Global)</span>
          <span class="legend-item"><i class="dot" style="background:#26890c"></i> Latinoamérica</span>
        </div>

        ${buildComparisonGroup("Analista", pctA, BENCHMARKS.world.A, BENCHMARKS.latam.A)}
        ${buildComparisonGroup("Investigador", pctI, BENCHMARKS.world.I, BENCHMARKS.latam.I)}
        ${buildComparisonGroup("Sintetizador", pctS, BENCHMARKS.world.S, BENCHMARKS.latam.S)}

        <p class="footnote">*Nota: Los valores de Mundo y Latinoamérica son benchmarks referenciales de literatura sobre estilos cognitivos y toma de decisiones organizacionales.</p>
      </div>
    </div>

    <div class="insight-box">
      <strong>💡 Lectura Regional (Mundo vs. Latinoamérica):</strong> ${prof.latamInsight}
    </div>

    <div id="mailStatus" class="status-msg">Enviando dashboard y diagnóstico automáticamente a ${email}...</div>
  `;
  resultBox.style.display = "block";
  resultBox.scrollIntoView({ behavior: "smooth" });

  const statusEl = document.getElementById("mailStatus");
  submitBtn.disabled = true;
  prevBtn.disabled = true;

  try {
    await emailjs.send(EMAILJS_SERVICE_ID, EMAILJS_TEMPLATE_ID, {
      to_email: email,
      user_name: name,
      profile: prof.name,
      summary: summary
    });
    statusEl.style.color = "#15803d";
    statusEl.textContent = `Correo enviado automáticamente a ${email}.`;
  } catch (err) {
    statusEl.style.color = "#b91c1c";
    statusEl.textContent = `Error al enviar correo: ${err.text || err.message || "Verifica tus credenciales de EmailJS"}`;
  } finally {
    submitBtn.disabled = false;
    prevBtn.disabled = false;
  }
}

renderPage();
</script>
</body>
</html>
"""

components.html(html_code, height=980, scrolling=True)
