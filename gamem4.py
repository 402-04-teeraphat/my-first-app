import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="เกมจับคู่สูตรคณิตศาสตร์", layout="wide")

html_game_code = r"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>เกมจับคู่สูตรคณิตศาสตร์ (จับเวลา 01:30)</title>
  <script>
    window.MathJax = {
      tex: { inlineMath: [['$', '$'], ['\\(', '\\)']] },
      svg: { fontCache: 'global' }
    };
  </script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.6.0/dist/confetti.browser.min.js"></script>
  <link href="https://fonts.googleapis.com/css2?family=Sarabun:wght@400;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg-1: #eef2f3;
      --bg-2: #cbd5e1;
      --primary: #2563eb;
      --primary-dark: #1d4ed8;
      --text: #1e293b;
      --muted: #475569;
    }
    * { box-sizing: border-box; }
    body {
      font-family: 'Sarabun', sans-serif;
      background: linear-gradient(135deg, var(--bg-1) 0%, var(--bg-2) 100%);
      min-height: 100vh;
      margin: 0;
      padding: 20px;
      display: flex;
      flex-direction: column;
      align-items: center;
      color: var(--text);
    }
    h1 {
      margin: 0 0 6px;
      font-size: clamp(1.5rem, 4vw, 2.2rem);
      text-align: center;
    }
    .subtitle {
      color: var(--muted);
      margin-bottom: 16px;
      text-align: center;
    }
    .toolbar {
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      justify-content: center;
      margin-bottom: 16px;
    }
    select, button {
      font-family: 'Sarabun', sans-serif;
      font-size: 1rem;
      font-weight: 600;
      border-radius: 10px;
      border: 1px solid #cbd5e1;
      padding: 8px 14px;
      cursor: pointer;
    }
    select { background: #fff; color: var(--text); }
    .stats-bar {
      display: flex;
      flex-wrap: wrap;
      gap: 18px;
      justify-content: center;
      background: #fff;
      padding: 10px 24px;
      border-radius: 999px;
      box-shadow: 0 4px 12px rgba(0, 0, 0, 0.08);
      margin-bottom: 22px;
      font-weight: 600;
    }
    .game-container {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
      width: 100%;
      max-width: 920px;
    }
    .column {
      display: flex;
      flex-direction: column;
      gap: 12px;
    }
    .column-title {
      text-align: center;
      font-weight: 700;
      background: rgba(255, 255, 255, 0.8);
      padding: 8px;
      border-radius: 8px;
    }
    .card {
      background: #fff;
      border: 2px solid #cbd5e1;
      border-radius: 12px;
      padding: 14px 18px;
      min-height: 66px;
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      font-weight: 600;
      cursor: pointer;
      user-select: none;
      box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
      transition: all 0.2s ease;
    }
    .card:hover:not(.matched):not(.wrong) {
      border-color: #3b82f6;
      transform: translateY(-2px);
    }
    .card.selected {
      background: #eff6ff;
      border-color: var(--primary);
      color: var(--primary-dark);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.22);
    }
    .card.wrong {
      background: #fef2f2 !important;
      border-color: #ef4444 !important;
      color: #b91c1c !important;
      animation: shake 0.35s ease-in-out;
    }
    .card.matched {
      opacity: 0;
      transform: scale(0.88);
      pointer-events: none;
      transition: opacity 0.45s ease 0.15s, transform 0.45s ease 0.15s;
    }
    @keyframes shake {
      0%, 100% { transform: translateX(0); }
      25% { transform: translateX(-7px); }
      75% { transform: translateX(7px); }
    }
    #restart-btn {
      margin-top: 26px;
      padding: 12px 28px;
      background: var(--primary);
      color: #fff;
      border: none;
      box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
    }
    #restart-btn:hover { background: var(--primary-dark); }
    #win-message {
      display: none;
      text-align: center;
      background: #fff;
      padding: 28px;
      border-radius: 16px;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.12);
      margin-top: 18px;
      max-width: 520px;
    }
    @media (max-width: 650px) {
      .game-container { gap: 12px; }
      .card { padding: 10px; font-size: 0.95rem; }
    }
  </style>
</head>
<body>
  <h1>📐 จับคู่สูตรคณิตศาสตร์</h1>
  <div class="subtitle">เลือก <b>ชื่อสูตร (ซ้าย)</b> คู่กับ <b>สูตร (ขวา)</b> ให้ครบในเวลา <b>01:30</b></div>

  <div class="toolbar">
    <select id="topic-select" onchange="initGame()">
      <option value="analytic">เรขาคณิตวิเคราะห์ ม.4</option>
      <option value="trig">ตรีโกณมิติพื้นฐาน</option>
    </select>
    <select id="time-select" onchange="initGame()">
      <option value="90" selected>เวลา 01:30 นาที</option>
      <option value="60">เวลา 01:00 นาที</option>
      <option value="120">เวลา 02:00 นาที</option>
    </select>
  </div>

  <div class="stats-bar">
    <div>จับคู่สำเร็จ: <span id="score">0</span> / <span id="total">0</span></div>
    <div>⏱️ เวลาเหลือ: <span id="timer">01:30</span></div>
    <div>🔥 คอมโบ: <span id="combo">0</span></div>
    <div>❌ ผิด: <span id="mistakes" style="color:#ef4444;">0</span></div>
  </div>

  <div class="game-container" id="game-board">
    <div class="column" id="left-col"><div class="column-title">ชื่อสูตร</div></div>
    <div class="column" id="right-col"><div class="column-title">สูตรคณิตศาสตร์</div></div>
  </div>

  <div id="win-message">
    <h2 id="win-title" style="margin-top:0;"></h2>
    <p id="final-stats"></p>
  </div>

  <button id="restart-btn" onclick="initGame()">เริ่มเล่นใหม่ / สลับโจทย์</button>

  <script>
    const DECKS = {
      analytic: [
        { id: 1, name: "ระยะห่างระหว่างจุด 2 จุด", formula: "$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$" },
        { id: 2, name: "จุดกึ่งกลาง", formula: "$\\left(\\frac{x_1+x_2}{2}, \\frac{y_1+y_2}{2}\\right)$" },
        { id: 3, name: "ความชันจากจุด 2 จุด", formula: "$m = \\frac{y_2 - y_1}{x_2 - x_1}$" },
        { id: 4, name: "ความชันจากรูปทั่วไป", formula: "$m = -\\frac{A}{B}$" },
        { id: 5, name: "เส้นตรงตั้งฉากกัน", formula: "$m_1 \\cdot m_2 = -1$" },
        { id: 6, name: "สมการเส้นตรง (จุด-ความชัน)", formula: "$y - y_1 = m(x - x_1)$" }
      ],
      trig: [
        { id: 1, name: "เอกลักษณ์พื้นฐาน", formula: "$\\sin^2\\theta + \\cos^2\\theta = 1$" },
        { id: 2, name: "แทนเจนต์", formula: "$\\tan\\theta = \\frac{\\sin\\theta}{\\cos\\theta}$" },
        { id: 3, name: "มุมสองเท่าของไซน์", formula: "$\\sin 2\\theta = 2\\sin\\theta\\cos\\theta$" },
        { id: 4, name: "มุมสองเท่าของโคไซน์", formula: "$\\cos 2\\theta = \\cos^2\\theta - \\sin^2\\theta$" }
      ]
    };

    const INITIAL_TIME = 90;
    let currentInitialTime = INITIAL_TIME;
    let timeRemaining = INITIAL_TIME;
    let timerInterval = null;
    let selectedLeft = null;
    let selectedRight = null;
    let matchedPairs = 0;
    let mistakes = 0;
    let combo = 0;
    let isProcessing = false;

    const scoreEl = document.getElementById('score');
    const totalEl = document.getElementById('total');
    const timerEl = document.getElementById('timer');
    const comboEl = document.getElementById('combo');
    const mistakesEl = document.getElementById('mistakes');
    const gameBoard = document.getElementById('game-board');
    const leftCol = document.getElementById('left-col');
    const rightCol = document.getElementById('right-col');
    const winMessage = document.getElementById('win-message');
    const winTitle = document.getElementById('win-title');
    const finalStats = document.getElementById('final-stats');
    const topicSelect = document.getElementById('topic-select');
    const timeSelect = document.getElementById('time-select');

    function shuffle(arr) {
      const copy = [...arr];
      for (let i = copy.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [copy[i], copy[j]] = [copy[j], copy[i]];
      }
      return copy;
    }

    function stopTimer() {
      clearInterval(timerInterval);
      timerInterval = null;
    }

    function updateTimer() {
      const safeTime = Math.max(0, timeRemaining);
      const m = String(Math.floor(safeTime / 60)).padStart(2, '0');
      const s = String(safeTime % 60).padStart(2, '0');
      timerEl.textContent = `${m}:${s}`;
      timerEl.style.color = safeTime <= 15 ? '#ef4444' : '#2563eb';
    }

    function startTimer() {
      stopTimer();
      const selectedSeconds = parseInt(timeSelect.value, 10);
      currentInitialTime = Number.isFinite(selectedSeconds) && selectedSeconds > 0
        ? selectedSeconds
        : INITIAL_TIME;
      timeRemaining = currentInitialTime;
      updateTimer();

      timerInterval = setInterval(() => {
        timeRemaining--;
        updateTimer();
        if (timeRemaining <= 0) {
          stopTimer();
          isProcessing = true;
          gameBoard.style.display = 'none';
          winMessage.style.display = 'block';
          winTitle.textContent = '⏰ หมดเวลา!';
          winTitle.style.color = '#ef4444';
          finalStats.textContent = `จับคู่ได้ ${matchedPairs} / ${currentDeck().length} คู่ (ผิด ${mistakes} ครั้ง)`;
        }
      }, 1000);
    }

    function currentDeck() {
      return DECKS[topicSelect.value] || DECKS.analytic;
    }

    function initGame() {
      const deck = currentDeck();
      selectedLeft = null;
      selectedRight = null;
      matchedPairs = 0;
      mistakes = 0;
      combo = 0;
      isProcessing = false;

      scoreEl.textContent = 0;
      totalEl.textContent = deck.length;
      comboEl.textContent = 0;
      mistakesEl.textContent = 0;
      winMessage.style.display = 'none';
      gameBoard.style.display = 'grid';

      leftCol.innerHTML = '<div class="column-title">ชื่อสูตร</div>';
      rightCol.innerHTML = '<div class="column-title">สูตรคณิตศาสตร์</div>';

      shuffle(deck).forEach(item => createCard(item, 'left', item.name, leftCol));
      shuffle(deck).forEach(item => createCard(item, 'right', item.formula, rightCol));

      startTimer();
      if (window.MathJax?.typesetPromise) {
        MathJax.typesetPromise([gameBoard]);
      }
    }

    function createCard(item, side, html, parent) {
      const card = document.createElement('div');
      card.className = 'card';
      card.dataset.id = item.id;
      card.dataset.side = side;
      card.innerHTML = html;
      card.addEventListener('click', () => handleSelect(card));
      parent.appendChild(card);
    }

    function handleSelect(card) {
      if (isProcessing || card.classList.contains('matched') || card.classList.contains('wrong')) return;
      const isLeft = card.dataset.side === 'left';
      const current = isLeft ? selectedLeft : selectedRight;

      if (current === card) {
        card.classList.remove('selected');
        if (isLeft) selectedLeft = null; else selectedRight = null;
        return;
      }
      if (current) current.classList.remove('selected');
      card.classList.add('selected');
      if (isLeft) selectedLeft = card; else selectedRight = card;

      if (selectedLeft && selectedRight) checkMatch();
    }

    function checkMatch() {
      isProcessing = true;
      const left = selectedLeft;
      const right = selectedRight;
      const deck = currentDeck();

      if (left.dataset.id === right.dataset.id) {
        left.classList.remove('selected');
        right.classList.remove('selected');
        left.classList.add('matched');
        right.classList.add('matched');
        matchedPairs++;
        combo++;
        scoreEl.textContent = matchedPairs;
        comboEl.textContent = combo;
        confetti({ particleCount: 35, spread: 55, origin: { y: 0.65 } });

        selectedLeft = null;
        selectedRight = null;
        isProcessing = false;

        if (matchedPairs === deck.length) {
          stopTimer();
          const used = Math.max(0, currentInitialTime - timeRemaining);
          const mins = Math.floor(used / 60);
          const secs = used % 60;
          const timeText = mins > 0 ? `${mins} นาที ${secs} วินาที` : `${secs} วินาที`;

          setTimeout(() => {
            gameBoard.style.display = 'none';
            winMessage.style.display = 'block';
            winTitle.textContent = '🎉 ยอดเยี่ยมมาก!';
            winTitle.style.color = '#16a34a';
            finalStats.textContent = `จับคู่ครบ ${deck.length} คู่ ในเวลา ${timeText} (ผิด ${mistakes} ครั้ง)`;
            confetti({ particleCount: 140, spread: 80, origin: { y: 0.6 } });
          }, 550);
        }
      } else {
        mistakes++;
        combo = 0;
        mistakesEl.textContent = mistakes;
        comboEl.textContent = combo;
        left.classList.remove('selected');
        right.classList.remove('selected');
        left.classList.add('wrong');
        right.classList.add('wrong');
        setTimeout(() => {
          left.classList.remove('wrong');
          right.classList.remove('wrong');
          selectedLeft = null;
          selectedRight = null;
          isProcessing = false;
        }, 550);
      }
    }

    initGame();
  </script>
</body>
</html>
"""

components.html(html_game_code, height=1050, scrolling=True)
