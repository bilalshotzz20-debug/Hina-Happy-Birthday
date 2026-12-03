
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Hina | A Universe of Her Own",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
#MainMenu,
footer {
    display: none !important;
}

.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: #080b18 !important;
}

[data-testid="stMainBlockContainer"],
.block-container {
    padding: 0 !important;
    margin: 0 !important;
    max-width: 100% !important;
}

iframe {
    width: 100% !important;
    border: none !important;
    display: block;
}

html, body {
    margin: 0 !important;
    padding: 0 !important;
    overflow-x: hidden !important;
}
</style>
""", unsafe_allow_html=True)


birthday_html = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
    --gold: #e8c995;
    --pink: #f3a9c6;
    --cream: #fff1e5;
    --night: #080b18;
}

* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
    width: 100%;
    min-height: 100%;
    background: var(--night);
    color: var(--cream);
    font-family: 'DM Sans', sans-serif;
}

body {
    overflow-x: hidden;
}

button {
    font-family: inherit;
}

#universe {
    position: relative;
    min-height: 1100px;
    overflow: hidden;
    background:
        radial-gradient(ellipse at 50% 35%, #28213d 0%, transparent 48%),
        radial-gradient(ellipse at 10% 90%, #3c1834 0%, transparent 38%),
        linear-gradient(145deg, #080b18, #151326 55%, #090b18);
}

#stars, #confetti {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
}

#stars { z-index: 0; }
#confetti { z-index: 10; }

.screen {
    position: relative;
    z-index: 2;
    min-height: 950px;
    padding: 55px 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    text-align: center;
}

.hidden {
    display: none !important;
}

.intro-content {
    width: min(620px, 100%);
    animation: appear 1.5s ease both;
}

.eyebrow {
    color: var(--gold);
    font-size: 10px;
    letter-spacing: 5px;
    text-transform: uppercase;
}

.intro-orb {
    width: 175px;
    height: 175px;
    margin: 38px auto;
    border-radius: 50%;
    display: grid;
    place-items: center;
    font-size: 72px;
    position: relative;
    background:
        radial-gradient(circle at 35% 30%, #f9d9dc, #c77d9c 40%, #48304d 75%);
    box-shadow:
        0 0 50px #e8a6c650,
        0 0 110px #bd81cc35,
        inset -15px -15px 35px #150d25;
    animation: float 4s ease-in-out infinite;
}

.intro-orb:before,
.intro-orb:after {
    content: "";
    position: absolute;
    inset: -17px;
    border: 1px solid #e8c99575;
    border-radius: 50%;
    transform: rotate(-25deg) scaleY(.34);
}

.intro-orb:after {
    inset: -30px;
    transform: rotate(35deg) scaleY(.5);
    border-color: #f3a9c660;
}

h1, h2, h3, p { margin-top: 0; }

.intro-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(45px, 9vw, 78px);
    font-weight: 400;
    line-height: 1;
    margin: 20px 0;
}

.intro-title span {
    color: var(--pink);
    font-style: italic;
}

.subtitle {
    color: #c7bfd0;
    font-size: 13px;
    line-height: 2;
    letter-spacing: 1px;
}

.gold-button {
    border: 1px solid #e8c9959c;
    color: #fff1e5;
    background: linear-gradient(120deg, #a66c82, #65405e);
    border-radius: 50px;
    padding: 16px 25px;
    margin: 12px 5px;
    cursor: pointer;
    font-size: 10px;
    letter-spacing: 3px;
    text-transform: uppercase;
    box-shadow: 0 0 35px #d68eb52c;
    transition: .3s;
}

.gold-button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 45px #e8c99565;
}

.main-content {
    width: min(760px, 100%);
    margin: auto;
    animation: appear 1.5s ease both;
}

.top-label {
    font-size: 10px;
    letter-spacing: 5px;
    color: var(--gold);
    text-transform: uppercase;
}

.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(55px, 11vw, 105px);
    line-height: .92;
    font-weight: 400;
    margin: 28px 0 18px;
}

.hero-title span {
    display: block;
    color: var(--pink);
    font-style: italic;
    text-shadow: 0 0 35px #f3a9c640;
}

.hero-sub {
    color: #c8bdce;
    letter-spacing: 2px;
    font-size: 11px;
    line-height: 2;
}

.planet-area {
    height: 245px;
    position: relative;
    display: grid;
    place-items: center;
    margin: 25px auto;
}

.planet {
    width: 132px;
    height: 132px;
    border-radius: 50%;
    background:
        radial-gradient(circle at 30% 25%, #ffe4e5, #d58cae 38%, #714b7d 72%, #211b39);
    box-shadow: 0 0 55px #d58cae75, inset -17px -15px 30px #160d2a;
    animation: float 5s ease-in-out infinite;
    position: relative;
}

.planet:after {
    content: "H";
    position: absolute;
    inset: 0;
    display: grid;
    place-items: center;
    color: #fff0e9;
    font-family: 'Cormorant Garamond', serif;
    font-size: 65px;
    text-shadow: 0 0 20px white;
}

.orbit {
    position: absolute;
    width: 235px;
    height: 85px;
    border: 1px solid #e8c9958a;
    border-radius: 50%;
    transform: rotate(-25deg);
}

.orbit.two {
    width: 280px;
    height: 115px;
    transform: rotate(38deg);
    border-color: #e9a8c66b;
}

.moon {
    position: absolute;
    width: 18px;
    height: 18px;
    top: 40px;
    right: calc(50% - 125px);
    border-radius: 50%;
    background: var(--gold);
    box-shadow: 0 0 22px var(--gold);
}

.message-card {
    width: min(520px, 100%);
    margin: 28px auto;
    padding: 24px;
    border: 1px solid #e8c99542;
    border-radius: 18px;
    background: linear-gradient(135deg, #ffffff0d, #ffffff04);
    backdrop-filter: blur(12px);
    box-shadow: 0 15px 60px #00000025;
}

.message-card p {
    font-family: 'Cormorant Garamond', serif;
    font-size: 23px;
    line-height: 1.6;
    color: #f5dce7;
    margin: 0;
}

.section-label {
    color: var(--gold);
    font-size: 10px;
    letter-spacing: 4px;
    text-transform: uppercase;
    margin: 25px 0 10px;
}

/* NEW PREMIUM CAKE */

.cake {
    width: 290px;
    height: 250px;
    position: relative;
    margin: 20px auto 28px;
    display: block;
    isolation: isolate;
}

.cake-plate {
    position: absolute;
    width: 280px;
    height: 23px;
    bottom: 7px;
    left: 5px;
    border-radius: 50%;
    background: linear-gradient(180deg, #fff8f5, #d9a5bd);
    box-shadow: 0 8px 25px #e8a6c650;
    z-index: 1;
}

.cake-bottom {
    position: absolute;
    width: 220px;
    height: 78px;
    left: 35px;
    bottom: 27px;
    border-radius: 12px 12px 22px 22px;
    background: linear-gradient(110deg, #d982a8, #f5b8d0 50%, #c8759e);
    box-shadow: 0 12px 25px #0005;
    z-index: 2;
}

.cake-bottom:before {
    content: "";
    position: absolute;
    width: 100%;
    height: 21px;
    top: -9px;
    left: 0;
    border-radius: 50%;
    background: #ffe5ed;
}

.cake-top {
    position: absolute;
    width: 180px;
    height: 52px;
    left: 55px;
    bottom: 96px;
    border-radius: 50%;
    background: linear-gradient(110deg, #f9c6d9, #ffeaf0, #e8a3c2);
    z-index: 3;
}

.cake-name {
    position: absolute;
    z-index: 5;
    width: 220px;
    left: 35px;
    bottom: 57px;
    text-align: center;
    color: #fff8f5;
    font-family: 'Cormorant Garamond', serif;
    font-size: 26px;
    font-weight: 600;
    letter-spacing: 2px;
    text-shadow: 0 2px 8px #8d3c65;
}

.cake-top-label {
    position: absolute;
    z-index: 6;
    width: 180px;
    left: 55px;
    bottom: 113px;
    text-align: center;
    color: #9c456f;
    font-size: 9px;
    font-weight: 600;
    letter-spacing: 1.2px;
}

.candle {
    position: absolute;
    width: 10px;
    height: 47px;
    bottom: 140px;
    z-index: 7;
    border-radius: 5px;
    background: repeating-linear-gradient(
        45deg,
        #fff0c9 0 6px,
        #d887ae 6px 11px
    );
    box-shadow: 0 0 8px #fff4;
}

.candle.one { left: 105px; }
.candle.two { left: 140px; }
.candle.three { left: 175px; }

.flame {
    position: absolute;
    width: 13px;
    height: 21px;
    top: -23px;
    left: -2px;
    border-radius: 50% 50% 45% 45%;
    background: radial-gradient(
        ellipse,
        #fffbd0 0%,
        #ffc35d 55%,
        #ff8050 100%
    );
    filter: drop-shadow(0 0 10px #ffc35d);
    animation: flicker .3s infinite alternate;
}

.blown .flame {
    display: none;
}

.birthday-actions {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 8px;
    margin: 15px auto;
}

.letter {
    width: min(520px, 100%);
    margin: 35px auto;
    padding: 28px 25px;
    background: linear-gradient(145deg, #fff1e5, #f3d9df);
    color: #4c3042;
    border-radius: 8px;
    box-shadow: 0 20px 70px #0008;
    text-align: left;
    animation: unfold .9s ease both;
}

.letter h3 {
    font-family: 'Cormorant Garamond', serif;
    font-size: 32px;
    font-weight: 500;
    color: #9c5977;
}

.letter p {
    font-family: 'Cormorant Garamond', serif;
    font-size: 20px;
    line-height: 1.65;
}

.signature {
    text-align: right;
    font-style: italic;
    color: #a65c80;
}

.footer {
    color: #998a9e;
    font-size: 10px;
    letter-spacing: 3px;
    margin-top: 45px;
    padding-bottom: 25px;
}

@keyframes float {
    0%,100% { transform: translateY(0); }
    50% { transform: translateY(-13px); }
}

@keyframes flicker {
    from { transform: scale(1) rotate(-4deg); }
    to { transform: scale(1.12) rotate(4deg); }
}

@keyframes appear {
    from { opacity: 0; transform: translateY(22px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes unfold {
    from {
        opacity: 0;
        transform: perspective(600px) rotateX(-25deg) scale(.9);
    }
    to {
        opacity: 1;
        transform: perspective(600px) rotateX(0) scale(1);
    }
}

@media(max-width: 420px) {
    #universe { min-height: 1150px; }

    .screen {
        min-height: 1050px;
        padding: 35px 14px;
    }

    .cake {
        transform: scale(.88);
        transform-origin: top center;
        margin-bottom: 0;
    }

    .message-card {
        padding: 18px;
    }

    .message-card p {
        font-size: 20px;
    }

    .gold-button {
        padding: 15px 17px;
        font-size: 9px;
        letter-spacing: 2px;
    }
}
</style>
</head>

<body>

<div id="universe">

<canvas id="stars"></canvas>
<canvas id="confetti"></canvas>

<!-- INTRO -->

<section class="screen" id="intro">
    <div class="intro-content">

        <div class="eyebrow">A special little universe</div>

        <div class="intro-orb">✦</div>

        <h1 class="intro-title">
            Something<br>
            <span>beautiful</span><br>
            awaits you.
        </h1>

        <p class="subtitle">
            Somewhere among all the stars,<br>
            one shines a little brighter.
        </p>

        <button class="gold-button" onclick="enterUniverse()">
            ENTER YOUR UNIVERSE ✨
        </button>

        <div class="footer">
            MADE WITH LOVE · JUST FOR YOU
        </div>

    </div>
</section>

<!-- BIRTHDAY SCREEN -->

<section class="screen hidden" id="main">

<div class="main-content">

    <div class="top-label">
        Tonight, the universe celebrates
    </div>

    <h1 class="hero-title">
        Happy Birthday
        <span>Hina.</span>
    </h1>

    <p class="hero-sub">
        A little universe. A million wishes.<br>
        And one very special person.
    </p>

    <div class="planet-area">
        <div class="orbit"></div>
        <div class="orbit two"></div>
        <div class="planet"></div>
        <div class="moon"></div>
    </div>

    <div class="message-card">
        <p>
            "Some people make the world brighter
            simply by being in it.
            Today, that light is all yours."
        </p>
    </div>

    <div class="section-label">
        MAKE A WISH, HINA
    </div>

    <!-- COMPLETE BIRTHDAY CAKE -->

    <div class="cake" id="cake">

        <div class="candle one">
            <div class="flame"></div>
        </div>

        <div class="candle two">
            <div class="flame"></div>
        </div>

        <div class="candle three">
            <div class="flame"></div>
        </div>

        <div class="cake-top"></div>

        <div class="cake-top-label">
            HAPPY BIRTHDAY
        </div>

        <div class="cake-bottom"></div>

        <div class="cake-name">
            HINA ♡
        </div>

        <div class="cake-plate"></div>

    </div>

    <div class="birthday-actions">

        <button class="gold-button" onclick="blowCandles()">
            ✨ BLOW THE CANDLES
        </button>

        <button class="gold-button" onclick="openLetter()">
            💌 OPEN YOUR LETTER
        </button>

        <button class="gold-button" onclick="toggleMusic()" id="musicBtn">
            ♫ PLAY MUSIC
        </button>

    </div>

    <div id="wishText" class="hidden message-card">
        <p>
            Your wish has been sent to the stars. ✨
            May beautiful things find their way to you.
        </p>
    </div>

    <div id="letter" class="letter hidden">

        <h3>Dear Hina,</h3>

        <p>
            Today is all about celebrating you.
            May your days be filled with genuine smiles,
            beautiful surprises, endless possibilities
            and moments that make your heart feel at home.
        </p>

        <p>
            May you always find reasons to dream,
            courage to grow and people who make life
            a little more beautiful.
        </p>

        <p>
            Keep shining in your own special way.
            The world is more beautiful with you in it.
        </p>

        <p class="signature">
            With lots of love,<br>
            Someone who wishes you the best ♡
        </p>

    </div>

    <div class="footer">
        IN A UNIVERSE OF BILLIONS · YOU ARE ONE OF A KIND
    </div>

</div>
</section>
</div>

<script>
const starsCanvas = document.getElementById("stars");
const starCtx = starsCanvas.getContext("2d");

const confettiCanvas = document.getElementById("confetti");
const confettiCtx = confettiCanvas.getContext("2d");

let stars = [];
let particles = [];
let audioContext = null;
let musicPlaying = false;
let musicTimer = null;

function resizeCanvas() {
    const box = document.getElementById("universe");
    const w = box.clientWidth;
    const h = box.scrollHeight;
    const dpr = window.devicePixelRatio || 1;

    starsCanvas.width = w * dpr;
    starsCanvas.height = h * dpr;
    confettiCanvas.width = w * dpr;
    confettiCanvas.height = h * dpr;

    starsCanvas.style.width = w + "px";
    starsCanvas.style.height = h + "px";
    confettiCanvas.style.width = w + "px";
    confettiCanvas.style.height = h + "px";

    starCtx.setTransform(dpr, 0, 0, dpr, 0, 0);
    confettiCtx.setTransform(dpr, 0, 0, dpr, 0, 0);

    stars = [];

    for(let i = 0; i < 150; i++) {
        stars.push({
            x: Math.random() * w,
            y: Math.random() * h,
            r: Math.random() * 1.5 + .3,
            a: Math.random(),
            speed: Math.random() * .015 + .003
        });
    }
}

function drawStars() {
    const w = starsCanvas.clientWidth;
    const h = starsCanvas.clientHeight;

    starCtx.clearRect(0, 0, w, h);

    stars.forEach(s => {
        s.a += s.speed;

        const alpha = .25 + Math.abs(Math.sin(s.a)) * .75;

        starCtx.beginPath();
        starCtx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
        starCtx.fillStyle = "rgba(255,231,205," + alpha + ")";
        starCtx.fill();
    });

    requestAnimationFrame(drawStars);
}

function burst(x, y) {
    const colors = [
        "#f3a9c6",
        "#e8c995",
        "#fff1e5",
        "#d8a8ec"
    ];

    for(let i = 0; i < 100; i++) {
        particles.push({
            x: x,
            y: y,
            vx: (Math.random() - .5) * 9,
            vy: (Math.random() - .8) * 10,
            life: 80 + Math.random() * 40,
            color: colors[Math.floor(Math.random() * colors.length)],
            size: 2 + Math.random() * 4,
            heart: Math.random() > .7
        });
    }
}

function drawConfetti() {
    const w = confettiCanvas.clientWidth;
    const h = confettiCanvas.clientHeight;

    confettiCtx.clearRect(0, 0, w, h);

    particles = particles.filter(p => p.life > 0);

    particles.forEach(p => {
        p.x += p.vx;
        p.y += p.vy;
        p.vy += .09;
        p.life--;

        confettiCtx.globalAlpha = Math.min(1, p.life / 35);
        confettiCtx.fillStyle = p.color;

        if(p.heart) {
            confettiCtx.font = (p.size * 4) + "px serif";
            confettiCtx.fillText("♥", p.x, p.y);
        } else {
            confettiCtx.fillRect(p.x, p.y, p.size, p.size * 1.8);
        }
    });

    confettiCtx.globalAlpha = 1;
    requestAnimationFrame(drawConfetti);
}

function enterUniverse() {
    document.getElementById("intro").classList.add("hidden");
    document.getElementById("main").classList.remove("hidden");

    resizeCanvas();

    setTimeout(() => {
        const box = document.getElementById("universe");
        burst(box.clientWidth / 2, box.scrollHeight * .25);
    }, 500);
}

function blowCandles() {
    document.getElementById("cake").classList.add("blown");
    document.getElementById("wishText").classList.remove("hidden");

    const box = document.getElementById("universe");

    burst(box.clientWidth / 2, box.scrollHeight * .63);
    playChime();
}

function openLetter() {
    document.getElementById("letter").classList.remove("hidden");

    const box = document.getElementById("universe");

    burst(box.clientWidth / 2, box.scrollHeight * .78);

    setTimeout(() => {
        document.getElementById("letter").scrollIntoView({
            behavior: "smooth",
            block: "center"
        });
    }, 100);
}

function playChime() {
    try {
        const ctx = new (
            window.AudioContext || window.webkitAudioContext
        )();

        [523, 659, 784].forEach((freq, i) => {
            const osc = ctx.createOscillator();
            const gain = ctx.createGain();

            osc.frequency.value = freq;
            osc.type = "sine";

            gain.gain.setValueAtTime(.001, ctx.currentTime + i * .16);
            gain.gain.exponentialRampToValueAtTime(
                .12, ctx.currentTime + i * .16 + .04
            );
            gain.gain.exponentialRampToValueAtTime(
                .001, ctx.currentTime + i * .16 + .7
            );

            osc.connect(gain);
            gain.connect(ctx.destination);

            osc.start(ctx.currentTime + i * .16);
            osc.stop(ctx.currentTime + i * .16 + .75);
        });
    } catch(e) {}
}

function toggleMusic() {
    const btn = document.getElementById("musicBtn");

    if(musicPlaying) {
        clearInterval(musicTimer);
        musicPlaying = false;
        btn.innerText = "♫ PLAY MUSIC";
        return;
    }

    try {
        audioContext = audioContext ||
            new (window.AudioContext || window.webkitAudioContext)();

        audioContext.resume();

        const notes = [523, 659, 784, 659, 587, 698, 880, 784];
        let index = 0;

        function note() {
            if(!audioContext || audioContext.state !== "running") return;

            const osc = audioContext.createOscillator();
            const gain = audioContext.createGain();

            osc.type = "sine";
            osc.frequency.value = notes[index % notes.length];

            gain.gain.setValueAtTime(.001, audioContext.currentTime);
            gain.gain.exponentialRampToValueAtTime(
                .055, audioContext.currentTime + .04
            );
            gain.gain.exponentialRampToValueAtTime(
                .001, audioContext.currentTime + .48
            );

            osc.connect(gain);
            gain.connect(audioContext.destination);

            osc.start();
            osc.stop(audioContext.currentTime + .5);

            index++;
        }

        note();
        musicTimer = setInterval(note, 520);
        musicPlaying = true;
        btn.innerText = "♫ STOP MUSIC";

    } catch(e) {
        btn.innerText = "MUSIC UNAVAILABLE";
    }
}

window.addEventListener("resize", resizeCanvas);

resizeCanvas();
drawStars();
drawConfetti();
</script>

</body>
</html>
"""

components.html(
    birthday_html,
    height=1200,
    scrolling=True
)
