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
  const EMAILJS_SERVICE_ID = "service_i42redu";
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
