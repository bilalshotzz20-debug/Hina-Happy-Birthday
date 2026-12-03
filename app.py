import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="For Hina ✦",
    page_icon="🎂",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],
[data-testid="stStatusWidget"],#MainMenu,footer{display:none!important;}
.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"],
[data-testid="stMainBlockContainer"]{background:#070912!important;}
[data-testid="stMainBlockContainer"],.block-container{
    padding:0!important;margin:0!important;max-width:100%!important;
}
iframe{width:100%!important;border:none!important;display:block;}
</style>
""", unsafe_allow_html=True)


HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@300;400;500;600&display=swap');

:root{
  --night:#070912; --gold:#e9c795; --gold-soft:#f6e2c2;
  --pink:#f6aacb; --rose:#e07fa6; --cream:#fdf1e6;
  --ink:#c9c0d6; --line:rgba(233,199,149,.28);
}

*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;}
html,body{
  margin:0;padding:0;background:var(--night);color:var(--cream);
  font-family:'Inter',system-ui,sans-serif;overflow-x:hidden;
  -webkit-font-smoothing:antialiased;
}
button{font-family:inherit;}

.aurora-wrap{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden;}
.aurora{position:absolute;border-radius:50%;filter:blur(90px);
  opacity:.42;mix-blend-mode:screen;will-change:transform;}
.a1{width:70vw;height:70vw;left:-25vw;top:-25vw;
    background:radial-gradient(circle,#4b2464 0%,transparent 66%);
    animation:drift1 26s ease-in-out infinite;}
.a2{width:60vw;height:60vw;right:-20vw;top:10vh;
    background:radial-gradient(circle,#6a2c4a 0%,transparent 66%);
    animation:drift2 32s ease-in-out infinite;}
.a3{width:75vw;height:75vw;left:5vw;bottom:-40vw;
    background:radial-gradient(circle,#243a63 0%,transparent 68%);
    animation:drift3 38s ease-in-out infinite;}
@keyframes drift1{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(6vw,4vh) scale(1.12)}}
@keyframes drift2{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(-7vw,6vh) scale(1.08)}}
@keyframes drift3{0%,100%{transform:translate(0,0) scale(1)}50%{transform:translate(4vw,-5vh) scale(1.15)}}

#stars{position:fixed;inset:0;z-index:0;pointer-events:none;}
#fx{position:fixed;inset:0;z-index:60;pointer-events:none;}

main{position:relative;z-index:2;}
.scene{padding:0 20px;}
.gone{display:none!important;}
.wrap{width:min(820px,100%);margin:0 auto;text-align:center;}

/* INTRO */
#intro{min-height:100vh;display:flex;align-items:center;justify-content:center;
  animation:fadeUp 1.4s cubic-bezier(.2,.8,.2,1) both;}
.eyebrow{font-size:10px;letter-spacing:6px;text-transform:uppercase;
  color:var(--gold);opacity:.85;margin:0 0 34px;}
.orb{width:160px;height:160px;margin:0 auto 40px;border-radius:50%;
  display:grid;place-items:center;font-size:58px;color:#fff6ee;position:relative;
  background:radial-gradient(circle at 34% 28%,#ffe1e6,#d18cae 40%,#4b3055 76%,#1a1230);
  box-shadow:0 0 60px rgba(232,166,198,.42),0 0 140px rgba(189,129,204,.22),
             inset -18px -18px 40px rgba(15,8,30,.9);
  animation:floaty 5.5s ease-in-out infinite;}
.orb::before,.orb::after{content:"";position:absolute;border-radius:50%;
  border:1px solid rgba(233,199,149,.5);inset:-18px;
  transform:rotate(-24deg) scaleY(.34);}
.orb::after{inset:-34px;transform:rotate(34deg) scaleY(.5);
  border-color:rgba(246,170,203,.32);}

.intro-title{font-family:'Cormorant Garamond',serif;font-weight:400;
  font-size:clamp(44px,8.5vw,80px);line-height:.98;margin:0 0 26px;letter-spacing:-.5px;}
.intro-title em{font-style:italic;
  background:linear-gradient(100deg,#f6aacb,#e9c795 45%,#d5a8ee 90%);
  -webkit-background-clip:text;background-clip:text;color:transparent;}
.lede{font-size:13px;line-height:2.1;color:var(--ink);letter-spacing:.8px;
  margin:0 0 40px;font-weight:300;}

/* BUTTONS */
.btn{position:relative;border:1px solid var(--line);color:var(--cream);
  background:linear-gradient(120deg,rgba(166,108,130,.55),rgba(101,64,94,.55));
  border-radius:999px;padding:16px 30px;cursor:pointer;
  font-size:10px;letter-spacing:3.4px;text-transform:uppercase;
  backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);
  box-shadow:0 0 34px rgba(214,142,181,.16),inset 0 1px 0 rgba(255,255,255,.09);
  transition:transform .3s cubic-bezier(.2,.8,.2,1),box-shadow .3s,border-color .3s;
  overflow:hidden;white-space:nowrap;}
.btn::after{content:"";position:absolute;inset:0;border-radius:999px;
  background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.22),transparent 70%);
  transform:translateX(-130%);transition:transform .7s ease;}
.btn:hover{transform:translateY(-3px);border-color:rgba(233,199,149,.62);
  box-shadow:0 12px 40px rgba(233,199,149,.22),inset 0 1px 0 rgba(255,255,255,.14);}
.btn:hover::after{transform:translateX(130%);}
.btn:active{transform:translateY(-1px) scale(.99);}
.btn.small{padding:13px 22px;font-size:9px;letter-spacing:2.6px;}
.btn.sing{background:linear-gradient(120deg,rgba(224,127,166,.85),rgba(122,79,139,.85));
  border-color:rgba(246,170,203,.7);
  box-shadow:0 0 34px rgba(246,170,203,.35),inset 0 1px 0 rgba(255,255,255,.18);}

/* MAIN */
#main{padding-top:70px;animation:fadeUp 1.2s cubic-bezier(.2,.8,.2,1) both;}
.tag{font-size:10px;letter-spacing:6px;text-transform:uppercase;
  color:var(--gold);opacity:.9;}
.hero{font-family:'Cormorant Garamond',serif;font-weight:400;
  font-size:clamp(52px,10.5vw,104px);line-height:.9;letter-spacing:-1.5px;margin:26px 0 22px;}
.hero em{display:block;font-style:italic;
  background:linear-gradient(100deg,#f6aacb,#e9c795 55%,#cfa6ef);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 34px rgba(246,170,203,.32));}
.hero-sub{font-size:11px;letter-spacing:2.4px;line-height:2.1;color:var(--ink);font-weight:300;}

.planet-box{width:min(340px,86vw);margin:26px auto 10px;}
.planet-svg{width:100%;height:auto;overflow:visible;animation:floaty 7s ease-in-out infinite;}

.quote{width:min(560px,100%);margin:26px auto;padding:26px 28px;border-radius:20px;
  border:1px solid rgba(233,199,149,.2);
  background:linear-gradient(140deg,rgba(255,255,255,.055),rgba(255,255,255,.014));
  backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  box-shadow:0 24px 70px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.07);}
.quote p{margin:0;font-family:'Cormorant Garamond',serif;font-style:italic;
  font-size:clamp(19px,3.4vw,23px);line-height:1.62;color:#f7e2ec;}

.section-label{font-size:10px;letter-spacing:5px;text-transform:uppercase;
  color:var(--gold);opacity:.9;margin:46px 0 4px;}
.cake-box{width:min(300px,80vw);margin:6px auto 6px;position:relative;}
.cake-svg{width:100%;height:auto;overflow:visible;}
.candle{cursor:pointer;}
.flame-g{transform-box:fill-box;transform-origin:center bottom;
  transition:opacity .28s ease,transform .28s ease;}
.candle.out .flame-g{opacity:0;transform:scale(.3) translateY(-6px);}
.smoke{opacity:0;fill:#cbc2d8;transform-box:fill-box;transform-origin:center bottom;}
.candle.out .smoke{animation:smoke 1.9s ease-out forwards;}
.candle.out .smoke:nth-of-type(2){animation-delay:.12s;}
.candle.out .smoke:nth-of-type(3){animation-delay:.24s;}
@keyframes smoke{0%{opacity:.55;transform:translateY(0) scale(.5);}
  100%{opacity:0;transform:translateY(-34px) scale(1.9);}}
.cake-hint{font-size:9.5px;letter-spacing:2.6px;text-transform:uppercase;
  color:#8d8298;margin:2px 0 22px;}

.actions{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:6px auto 0;}
.btn.ghost{background:rgba(255,255,255,.03);}

.wish{width:min(520px,100%);margin:22px auto 0;padding:22px 24px;border-radius:18px;
  border:1px solid rgba(246,170,203,.32);
  background:linear-gradient(140deg,rgba(246,170,203,.11),rgba(233,199,149,.05));
  animation:fadeUp .8s cubic-bezier(.2,.8,.2,1) both;}
.wish p{margin:0;font-family:'Cormorant Garamond',serif;font-size:20px;line-height:1.6;color:#fbe6ef;}

.footer{font-size:9px;letter-spacing:4px;text-transform:uppercase;
  color:#7d7288;margin:60px 0 46px;}

/* ============ SONG / LYRICS PANEL ============ */
#songStage{
  position:fixed;inset:0;z-index:85;display:none;
  align-items:center;justify-content:center;padding:24px;
  background:radial-gradient(circle at 50% 40%,rgba(30,12,44,.9),rgba(5,6,14,.94));
  backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);
}
#songStage.on{display:flex;animation:fadeIn .5s ease both;}
.song-inner{width:min(680px,100%);text-align:center;}
.song-eyebrow{font-size:10px;letter-spacing:6px;text-transform:uppercase;
  color:var(--gold);opacity:.9;margin:0 0 26px;}
.song-title{font-family:'Cormorant Garamond',serif;font-weight:400;
  font-size:clamp(36px,7vw,60px);line-height:1;margin:0 0 8px;letter-spacing:-.5px;}
.song-title em{font-style:italic;
  background:linear-gradient(100deg,#f6aacb,#e9c795 55%,#cfa6ef);
  -webkit-background-clip:text;background-clip:text;color:transparent;}
#lyricsBox{margin:28px 0 18px;}
.lyr-line{font-family:'Cormorant Garamond',serif;font-size:clamp(20px,3.6vw,28px);
  line-height:1.65;margin:0 0 8px;color:rgba(201,192,214,.42);
  transition:color .35s ease,transform .35s ease;}
.lyr-line.active{color:#f5dce7;}
.lyr-word{transition:color .25s ease,text-shadow .25s ease,transform .25s ease;
  display:inline-block;padding:0 2px;border-radius:4px;}
.lyr-word.sung{color:#fff;text-shadow:0 0 20px rgba(246,170,203,.9);
  transform:translateY(-1px) scale(1.04);}
.lyr-word.now{
  color:#fff;
  background:linear-gradient(100deg,#f6aacb,#e9c795);
  -webkit-background-clip:text;background-clip:text;
  text-shadow:0 0 30px rgba(246,170,203,.95);
  transform:translateY(-2px) scale(1.09);
}
.song-bars{display:flex;gap:4px;justify-content:center;align-items:flex-end;
  height:26px;margin:12px auto 24px;}
.song-bars span{width:3px;height:8px;border-radius:2px;
  background:linear-gradient(180deg,#f6aacb,#e9c795);opacity:.85;
  animation:barPulse 1s ease-in-out infinite;}
.song-bars span:nth-child(2){animation-delay:.12s;}
.song-bars span:nth-child(3){animation-delay:.24s;}
.song-bars span:nth-child(4){animation-delay:.36s;}
.song-bars span:nth-child(5){animation-delay:.48s;}
@keyframes barPulse{0%,100%{height:8px;opacity:.55}50%{height:24px;opacity:1}}
.song-end{opacity:0;transition:opacity .6s ease;color:#f7e2ec;
  font-family:'Cormorant Garamond',serif;font-style:italic;font-size:22px;
  margin-top:10px;}
.song-end.on{opacity:1;}
.song-controls{margin-top:14px;}

@media(max-width:520px){
  #main{padding-top:44px;}
  .quote{padding:20px;}
  .btn{padding:14px 20px;letter-spacing:2.4px;font-size:9px;}
  .eyebrow{letter-spacing:4px;}
  .lyr-line{line-height:1.55;}
}

/* LETTER MODAL */
.modal{position:fixed;inset:0;z-index:90;display:none;
  align-items:center;justify-content:center;padding:24px;
  background:rgba(5,6,14,.72);
  backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);}
.modal.open{display:flex;animation:fadeIn .4s ease both;}
.letter{position:relative;width:min(520px,100%);max-height:84vh;overflow-y:auto;
  padding:40px 34px 34px;border-radius:14px;
  background:linear-gradient(155deg,#fff5ec,#f7dde4 60%,#f2cdd9);
  color:#4a2e40;text-align:left;
  box-shadow:0 40px 110px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,255,.9);
  animation:unfold .8s cubic-bezier(.2,.8,.2,1) both;}
.letter::before{content:"";position:absolute;inset:12px;
  border:1px solid rgba(156,89,119,.22);border-radius:8px;pointer-events:none;}
.letter h3{font-family:'Cormorant Garamond',serif;font-weight:500;
  font-size:34px;color:#9c5977;margin:0 0 18px;}
.letter p{font-family:'Cormorant Garamond',serif;font-size:19.5px;line-height:1.72;
  margin:0 0 16px;}
.letter p.sign{text-align:right;font-style:italic;color:#a65c80;margin-top:26px;}
.close{position:absolute;top:14px;right:14px;z-index:2;
  width:34px;height:34px;border-radius:50%;cursor:pointer;
  border:1px solid rgba(156,89,119,.35);background:rgba(255,255,255,.5);
  color:#9c5977;font-size:16px;line-height:1;display:grid;place-items:center;
  transition:background .2s,transform .2s;}
.close:hover{background:#fff;transform:rotate(90deg);}

.flash{position:fixed;inset:0;z-index:70;pointer-events:none;opacity:0;
  background:radial-gradient(circle at 50% 45%,rgba(255,235,245,.9),rgba(246,170,203,0) 62%);}
.flash.on{animation:flash .9s ease-out forwards;}
@keyframes flash{0%{opacity:0}18%{opacity:1}100%{opacity:0}}
@keyframes floaty{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes fadeUp{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes unfold{
  from{opacity:0;transform:perspective(900px) rotateX(-18deg) translateY(30px) scale(.94);}
  to{opacity:1;transform:perspective(900px) rotateX(0) translateY(0) scale(1);}
}
@keyframes flick{
  from{transform:scale(1) rotate(-3deg)}to{transform:scale(1.1) rotate(3deg)}
}
.flame{animation:flick .26s ease-in-out infinite alternate;
  transform-box:fill-box;transform-origin:center bottom;}
</style>
</head>

<body>

<div class="aurora-wrap">
  <div class="aurora a1"></div>
  <div class="aurora a2"></div>
  <div class="aurora a3"></div>
</div>
<canvas id="stars"></canvas>
<canvas id="fx"></canvas>
<div class="flash" id="flash"></div>

<main>

  <!-- INTRO -->
  <section id="intro" class="scene">
    <div class="wrap">
      <p class="eyebrow">A tiny universe · made just for Hina</p>
      <div class="orb">✦</div>
      <h1 class="intro-title">Happy<br><em>Birthday</em><br>Hina.</h1>
      <p class="lede">
        Somewhere among all the stars,<br>
        one shines a little brighter tonight.
      </p>
      <button class="btn" id="enterBtn">Enter Hina's universe ✦</button>
    </div>
  </section>

  <!-- MAIN -->
  <section id="main" class="scene gone">
    <div class="wrap">
      <div class="tag">Tonight, the universe celebrates</div>
      <h1 class="hero">Happy Birthday<em>Hina.</em></h1>
      <p class="hero-sub">
        A little universe. A million wishes.<br>
        And one very irreplaceable person.
      </p>

      <div class="planet-box">
        <svg class="planet-svg" viewBox="-170 -170 340 340" aria-hidden="true">
          <defs>
            <radialGradient id="pg" cx="32%" cy="26%" r="74%">
              <stop offset="0%" stop-color="#ffe7ea"/>
              <stop offset="36%" stop-color="#e59cbc"/>
              <stop offset="70%" stop-color="#7a4f8b"/>
              <stop offset="100%" stop-color="#231a3c"/>
            </radialGradient>
            <radialGradient id="pglow">
              <stop offset="55%" stop-color="rgba(246,170,203,0)"/>
              <stop offset="100%" stop-color="rgba(246,170,203,.22)"/>
            </radialGradient>
          </defs>
          <circle r="158" fill="url(#pglow)"/>
          <g transform="rotate(-20)">
            <ellipse rx="152" ry="47" fill="none"
                     stroke="rgba(233,199,149,.42)" stroke-width="1"/>
            <circle r="4.5" fill="#f6e2c2">
              <animateMotion dur="17s" repeatCount="indefinite"
                path="M152,0 A152,47 0 1,1 -152,0 A152,47 0 1,1 152,0"/>
            </circle>
          </g>
          <g transform="rotate(33)">
            <ellipse rx="126" ry="36" fill="none"
                     stroke="rgba(246,170,203,.28)" stroke-width="1"/>
            <circle r="3" fill="#f6aacb">
              <animateMotion dur="11s" repeatCount="indefinite"
                path="M126,0 A126,36 0 1,0 -126,0 A126,36 0 1,0 126,0"/>
            </circle>
          </g>
          <circle r="70" fill="url(#pg)"/>
          <text y="16" text-anchor="middle"
                font-family="Cormorant Garamond,serif" font-size="62"
                fill="#fff5ee" opacity=".94">H</text>
        </svg>
      </div>

      <div class="quote">
        <p>“Some people make the world brighter simply by being in it.
           Today, that light is all yours, Hina.”</p>
      </div>

      <!-- 🎵 SING HAPPY BIRTHDAY BUTTON -->
      <div style="margin:30px auto 8px;">
        <button class="btn sing" id="singBtn">🎵 Sing "Happy Birthday" to Hina</button>
      </div>

      <div class="section-label">Make a wish, Hina</div>

      <!-- CAKE -->
      <div class="cake-box">
        <svg class="cake-svg" viewBox="0 0 320 300" aria-label="Birthday cake">
          <defs>
            <linearGradient id="tierA" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stop-color="#f9cfe2"/>
              <stop offset=".45" stop-color="#e993b7"/>
              <stop offset="1" stop-color="#b5678f"/>
            </linearGradient>
            <linearGradient id="tierB" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stop-color="#ffe6f0"/>
              <stop offset=".5" stop-color="#f4b7d1"/>
              <stop offset="1" stop-color="#d189aa"/>
            </linearGradient>
            <linearGradient id="plateG" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stop-color="#fffaf6"/>
              <stop offset="1" stop-color="#d7a4bb"/>
            </linearGradient>
            <linearGradient id="candleG" x1="0" y1="0" x2="1" y2="1">
              <stop offset="0" stop-color="#fff4d4"/>
              <stop offset=".45" stop-color="#f0a6c4"/>
              <stop offset="1" stop-color="#fff4d4"/>
            </linearGradient>
            <radialGradient id="flameG" cx="50%" cy="72%" r="62%">
              <stop offset="0" stop-color="#fffdf0"/>
              <stop offset="42%" stop-color="#ffcb60"/>
              <stop offset="100%" stop-color="#ff7a45"/>
            </radialGradient>
            <radialGradient id="flameHalo">
              <stop offset="0" stop-color="rgba(255,196,100,.55)"/>
              <stop offset="100%" stop-color="rgba(255,196,100,0)"/>
            </radialGradient>
          </defs>

          <ellipse cx="160" cy="272" rx="126" ry="17" fill="url(#plateG)" opacity=".95"/>
          <ellipse cx="160" cy="270" rx="126" ry="15" fill="#ffeef4" opacity=".35"/>

          <rect x="52" y="182" width="216" height="86" rx="16" fill="url(#tierA)"/>
          <rect x="52" y="182" width="216" height="86" rx="16" fill="url(#tierA)" opacity=".55"/>
          <ellipse cx="160" cy="182" rx="108" ry="17" fill="#fff2f7"/>
          <g fill="#fff2f7">
            <circle cx="66"  cy="194" r="12"/>
            <circle cx="92"  cy="198" r="9"/>
            <circle cx="118" cy="200" r="13"/>
            <circle cx="146" cy="196" r="8"/>
            <circle cx="174" cy="201" r="12"/>
            <circle cx="202" cy="196" r="9"/>
            <circle cx="228" cy="199" r="13"/>
            <circle cx="252" cy="193" r="10"/>
          </g>

          <text x="160" y="240" text-anchor="middle"
                font-family="Cormorant Garamond,serif" font-size="27"
                letter-spacing="3" fill="#fff7f2">HINA ♡</text>

          <rect x="94" y="112" width="132" height="74" rx="14" fill="url(#tierB)"/>
          <ellipse cx="160" cy="112" rx="66" ry="12" fill="#fffafc"/>
          <g fill="#fffafc">
            <circle cx="104" cy="120" r="8"/>
            <circle cx="126" cy="123" r="6"/>
            <circle cx="150" cy="121" r="9"/>
            <circle cx="174" cy="124" r="6"/>
            <circle cx="196" cy="120" r="8"/>
            <circle cx="216" cy="122" r="7"/>
          </g>

          <g opacity=".85">
            <rect x="86"  y="216" width="6" height="2.6" rx="1.3" fill="#ffe8a8" transform="rotate(-20 89 217)"/>
            <rect x="126" y="228" width="6" height="2.6" rx="1.3" fill="#c7a6f0" transform="rotate(28 129 229)"/>
            <rect x="196" y="222" width="6" height="2.6" rx="1.3" fill="#ffe8a8" transform="rotate(-34 199 223)"/>
            <rect x="228" y="210" width="6" height="2.6" rx="1.3" fill="#c7a6f0" transform="rotate(16 231 211)"/>
            <rect x="112" y="212" width="6" height="2.6" rx="1.3" fill="#ffffff" opacity=".7" transform="rotate(42 115 213)"/>
          </g>

          <g class="candle" data-i="0">
            <rect x="122" y="66" width="8" height="48" rx="4" fill="url(#candleG)"/>
            <circle class="smoke" cx="126" cy="58" r="4"/>
            <circle class="smoke" cx="130" cy="52" r="3"/>
            <g class="flame-g">
              <circle cx="126" cy="54" r="18" fill="url(#flameHalo)"/>
              <path class="flame" d="M126,44 C 118,52 118,62 126,68 C 134,62 134,52 126,44 Z" fill="url(#flameG)"/>
            </g>
          </g>
          <g class="candle" data-i="1">
            <rect x="156" y="62" width="8" height="52" rx="4" fill="url(#candleG)"/>
            <circle class="smoke" cx="160" cy="54" r="4"/>
            <circle class="smoke" cx="164" cy="48" r="3"/>
            <g class="flame-g">
              <circle cx="160" cy="50" r="18" fill="url(#flameHalo)"/>
              <path class="flame" d="M160,40 C 152,48 152,58 160,64 C 168,58 168,48 160,40 Z" fill="url(#flameG)"/>
            </g>
          </g>
          <g class="candle" data-i="2">
            <rect x="190" y="66" width="8" height="48" rx="4" fill="url(#candleG)"/>
            <circle class="smoke" cx="194" cy="58" r="4"/>
            <circle class="smoke" cx="198" cy="52" r="3"/>
            <g class="flame-g">
              <circle cx="194" cy="54" r="18" fill="url(#flameHalo)"/>
              <path class="flame" d="M194,44 C 186,52 186,62 194,68 C 202,62 202,52 194,44 Z" fill="url(#flameG)"/>
            </g>
          </g>
        </svg>
      </div>

      <p class="cake-hint">tap a candle · or blow them all at once</p>

      <div class="actions">
        <button class="btn" id="blowBtn">✦ Blow the candles</button>
        <button class="btn ghost" id="letterBtn">💌 Open your letter</button>
        <button class="btn ghost" id="musicBtn">♫ Ambient music</button>
      </div>

      <div class="wish gone" id="wish">
        <p>Your wish has been carried to the stars ✨<br>
           May beautiful things quietly find their way to you, Hina.</p>
      </div>

      <div class="footer">In a universe of billions · Hina is one of a kind</div>
    </div>
  </section>
</main>

<!-- ============ SONG STAGE ============ -->
<div id="songStage">
  <div class="song-inner">
    <p class="song-eyebrow">Now playing · a little song just for you</p>
    <h2 class="song-title">Happy Birthday, <em>Hina</em></h2>
    <div class="song-bars">
      <span></span><span></span><span></span><span></span><span></span>
    </div>
    <div id="lyricsBox"></div>
    <p class="song-end" id="songEnd">🎉 Happy Birthday, Hina! 🎉</p>
    <div class="song-controls">
      <button class="btn ghost" id="stopSongBtn">✕ Stop</button>
    </div>
  </div>
</div>

<!-- ============ LETTER ============ -->
<div class="modal" id="modal">
  <div class="letter">
    <button class="close" id="closeBtn" aria-label="Close">✕</button>
    <h3>Dear Hina,</h3>
    <p>Today is entirely about you — about the light you bring into rooms
       without even trying, and the quiet way you make ordinary days
       feel a little more worth remembering.</p>
    <p>May this year hand you genuine smiles, soft surprises, and
       moments that make your heart feel completely at home. May you
       always find reasons to dream, courage to grow, and people who
       love you loudly.</p>
    <p>Keep shining exactly the way you do. The world is measurably
       more beautiful with you in it.</p>
    <p class="sign">With all my love,<br>someone who wishes you everything ♡</p>
  </div>
</div>

<script>
(() => {
"use strict";

/* ---------------------------------------------------------
   STARFIELD
--------------------------------------------------------- */
const starsCv = document.getElementById('stars');
const sctx = starsCv.getContext('2d');
const fxCv = document.getElementById('fx');
const fctx = fxCv.getContext('2d');

let W = 0, H = 0, DPR = 1;
let starsArr = [], shooting = [], confetti = [];

function resize() {
  DPR = Math.min(window.devicePixelRatio || 1, 2);
  W = window.innerWidth;
  H = window.innerHeight;
  [starsCv, fxCv].forEach(cv => {
    cv.width = W * DPR;
    cv.height = H * DPR;
    cv.style.width = W + 'px';
    cv.style.height = H + 'px';
  });
  sctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  fctx.setTransform(DPR, 0, 0, DPR, 0, 0);

  const count = Math.min(260, Math.round((W * H) / 8500));
  starsArr = Array.from({ length: count }, () => ({
    x: Math.random() * W,
    y: Math.random() * H,
    r: Math.random() * 1.35 + 0.25,
    base: Math.random() * 0.45 + 0.18,
    ph: Math.random() * Math.PI * 2,
    sp: Math.random() * 1.4 + 0.35,
    pink: Math.random() > 0.86
  }));
}

function drawStars(t) {
  sctx.clearRect(0, 0, W, H);
  for (const s of starsArr) {
    const a = s.base + (Math.sin(t * 0.001 * s.sp + s.ph) * 0.5 + 0.5) * (1 - s.base);
    sctx.beginPath();
    sctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
    sctx.fillStyle = s.pink
      ? `rgba(246,170,203,${a})`
      : `rgba(255,238,218,${a})`;
    sctx.fill();
  }
  if (Math.random() < 0.0045 && shooting.length < 3) {
    shooting.push({
      x: Math.random() * W * 0.8,
      y: Math.random() * H * 0.45,
      vx: 6 + Math.random() * 4,
      vy: 2.4 + Math.random() * 2,
      life: 1
    });
  }
  for (let i = shooting.length - 1; i >= 0; i--) {
    const s = shooting[i];
    s.x += s.vx; s.y += s.vy; s.life -= 0.012;
    if (s.life <= 0 || s.x > W + 60 || s.y > H + 60) { shooting.splice(i, 1); continue; }
    const tailX = s.x - s.vx * 9;
    const tailY = s.y - s.vy * 9;
    const g = sctx.createLinearGradient(s.x, s.y, tailX, tailY);
    g.addColorStop(0, `rgba(255,247,235,${s.life})`);
    g.addColorStop(1, 'rgba(255,247,235,0)');
    sctx.strokeStyle = g;
    sctx.lineWidth = 1.7;
    sctx.lineCap = 'round';
    sctx.beginPath();
    sctx.moveTo(s.x, s.y);
    sctx.lineTo(tailX, tailY);
    sctx.stroke();
  }
  requestAnimationFrame(drawStars);
}

/* ---------------------------------------------------------
   CONFETTI
--------------------------------------------------------- */
const COLORS = ['#f6aacb', '#e9c795', '#fff1e6', '#cfa6ef', '#ffd166', '#a8d8ff'];

function burst(cx, cy, n = 110) {
  for (let i = 0; i < n; i++) {
    const ang = Math.random() * Math.PI * 2;
    const sp = 2.2 + Math.random() * 9.5;
    confetti.push({
      x: cx, y: cy,
      vx: Math.cos(ang) * sp,
      vy: Math.sin(ang) * sp - 3.4,
      life: 80 + Math.random() * 70,
      size: 2 + Math.random() * 4.2,
      rot: Math.random() * Math.PI,
      vr: (Math.random() - 0.5) * 0.3,
      color: COLORS[(Math.random() * COLORS.length) | 0],
      shape: Math.random() < 0.18 ? 'heart' : (Math.random() < 0.5 ? 'rect' : 'dot')
    });
  }
}

function drawConfetti() {
  fctx.clearRect(0, 0, W, H);
  for (let i = confetti.length - 1; i >= 0; i--) {
    const p = confetti[i];
    p.x += p.vx; p.y += p.vy;
    p.vy += 0.145; p.vx *= 0.992;
    p.rot += p.vr;
    p.life--;
    if (p.life <= 0 || p.y > H + 90) { confetti.splice(i, 1); continue; }
    fctx.globalAlpha = Math.min(1, p.life / 34);
    fctx.fillStyle = p.color;
    if (p.shape === 'heart') {
      fctx.font = (p.size * 4.4) + 'px serif';
      fctx.fillText('♥', p.x, p.y);
    } else if (p.shape === 'dot') {
      fctx.beginPath();
      fctx.arc(p.x, p.y, p.size * 0.62, 0, Math.PI * 2);
      fctx.fill();
    } else {
      fctx.save();
      fctx.translate(p.x, p.y);
      fctx.rotate(p.rot);
      fctx.fillRect(-p.size / 2, -p.size * 0.9, p.size, p.size * 1.8);
      fctx.restore();
    }
  }
  fctx.globalAlpha = 1;
  requestAnimationFrame(drawConfetti);
}

/* ---------------------------------------------------------
   AUDIO CORE
--------------------------------------------------------- */
let actx = null, master = null, reverb = null, revGain = null;
let ambOn = false, ambTimer = null;

function initAudio() {
  if (actx) return;
  actx = new (window.AudioContext || window.webkitAudioContext)();

  const lp = actx.createBiquadFilter();
  lp.type = 'lowpass';
  lp.frequency.value = 3200;

  master = actx.createGain();
  master.gain.value = 0.0001;
  master.connect(lp).connect(actx.destination);

  // simple reverb via feedback delay
  reverb = actx.createDelay(0.6);
  reverb.delayTime.value = 0.19;
  const fb = actx.createGain(); fb.gain.value = 0.32;
  const wet = actx.createGain(); wet.gain.value = 0.22;
  const wetLp = actx.createBiquadFilter();
  wetLp.type = 'lowpass';
  wetLp.frequency.value = 2400;

  reverb.connect(wetLp).connect(wet).connect(master);
  reverb.connect(fb).connect(reverb);
  revGain = wet;
}

/* ---------------------------------------------------------
   HAPPY BIRTHDAY SONG  (sung for Hina)
--------------------------------------------------------- */
const LYRICS = [
  ["Hap-", "py", "Birth-", "day", "to", "you"],
  ["Hap-", "py", "Birth-", "day", "to", "you"],
  ["Hap-", "py", "Birth-", "day", "dear", "Hi-", "na"],
  ["Hap-", "py", "Birth-", "day", "to", "you"]
];

// Notes:  name, freq, beats, line, word
const SONG = [
  // "Happy Birthday to you"
  { f: 392.00, b: 0.75, line: 0, word: 0 },
  { f: 392.00, b: 0.25, line: 0, word: 1 },
  { f: 440.00, b: 1.00, line: 0, word: 2 },
  { f: 392.00, b: 1.00, line: 0, word: 3 },
  { f: 523.25, b: 1.00, line: 0, word: 4 },
  { f: 493.88, b: 2.00, line: 0, word: 5 },
  // "Happy Birthday to you"
  { f: 392.00, b: 0.75, line: 1, word: 0 },
  { f: 392.00, b: 0.25, line: 1, word: 1 },
  { f: 440.00, b: 1.00, line: 1, word: 2 },
  { f: 392.00, b: 1.00, line: 1, word: 3 },
  { f: 587.33, b: 1.00, line: 1, word: 4 },
  { f: 523.25, b: 2.00, line: 1, word: 5 },
  // "Happy Birthday dear Hina"
  { f: 392.00, b: 0.75, line: 2, word: 0 },
  { f: 392.00, b: 0.25, line: 2, word: 1 },
  { f: 783.99, b: 1.00, line: 2, word: 2 },
  { f: 659.25, b: 1.00, line: 2, word: 3 },
  { f: 523.25, b: 1.00, line: 2, word: 4 },
  { f: 493.88, b: 1.00, line: 2, word: 5 },
  { f: 440.00, b: 2.00, line: 2, word: 6 },
  // "Happy Birthday to you"
  { f: 698.46, b: 0.75, line: 3, word: 0 },
  { f: 698.46, b: 0.25, line: 3, word: 1 },
  { f: 659.25, b: 1.00, line: 3, word: 2 },
  { f: 523.25, b: 1.00, line: 3, word: 3 },
  { f: 587.33, b: 1.00, line: 3, word: 4 },
  { f: 523.25, b: 2.00, line: 3, word: 5 }
];

const TEMPO = 100;             // BPM
const BEAT  = 60 / TEMPO;      // seconds per beat

let songPlaying = false;
let songTimeouts = [];
let lyrEls = [];               // [line][word] => span

/* Build the lyrics panel */
function buildLyrics() {
  const box = document.getElementById('lyricsBox');
  box.innerHTML = '';
  lyrEls = [];
  LYRICS.forEach((words, li) => {
    const p = document.createElement('p');
    p.className = 'lyr-line';
    const rowEls = [];
    words.forEach((w, wi) => {
      const s = document.createElement('span');
      s.className = 'lyr-word';
      s.textContent = w + (wi < words.length - 1 ? ' ' : '');
      p.appendChild(s);
      rowEls.push(s);
    });
    box.appendChild(p);
    lyrEls.push(rowEls);
  });
}
buildLyrics();

/* Vocal-ish note synth */
function singNote(freq, startTime, duration, velocity) {
  const t0 = startTime;

  const osc1 = actx.createOscillator();
  const osc2 = actx.createOscillator();
  const sub  = actx.createOscillator();

  osc1.type = 'triangle';
  osc2.type = 'sine';
  sub.type  = 'sine';

  osc1.frequency.value = freq;
  osc2.frequency.value = freq * 2;
  sub.frequency.value  = freq * 0.5;

  // gentle vibrato
  const lfo = actx.createOscillator();
  const lfoGain = actx.createGain();
  lfo.frequency.value = 5.4;
  lfoGain.gain.value = freq * 0.013;
  lfo.connect(lfoGain);
  lfoGain.connect(osc1.frequency);
  lfoGain.connect(osc2.frequency);

  // formant filter for "voice" feel
  const bp = actx.createBiquadFilter();
  bp.type = 'bandpass';
  bp.frequency.value = Math.min(1800, freq * 3);
  bp.Q.value = 1.1;

  const g1 = actx.createGain(); g1.gain.value = 0.55;
  const g2 = actx.createGain(); g2.gain.value = 0.22;
  const g3 = actx.createGain(); g3.gain.value = 0.18;
  const g4 = actx.createGain(); g4.gain.value = 0.12; // formant send

  osc1.connect(g1).connect(master);
  osc2.connect(g2).connect(master);
  sub .connect(g3).connect(master);
  osc1.connect(g4).connect(bp).connect(master);
  bp.connect(reverb);

  // envelope on the sub-mix
  const env = actx.createGain();
  g1.disconnect(); g1.connect(env);
  g2.disconnect(); g2.connect(env);
  g3.disconnect(); g3.connect(env);
  g4.disconnect(); g4.connect(env);
  env.connect(master);

  const attack  = 0.055;
  const release = Math.min(0.22, duration * 0.28);
  const peak    = velocity;

  env.gain.setValueAtTime(0.0001, t0);
  env.gain.exponentialRampToValueAtTime(peak, t0 + attack);
  env.gain.setValueAtTime(peak, t0 + duration - release);
  env.gain.exponentialRampToValueAtTime(0.0001, t0 + duration);

  const stopAt = t0 + duration + 0.05;
  osc1.start(t0); osc1.stop(stopAt);
  osc2.start(t0); osc2.stop(stopAt);
  sub .start(t0); sub .stop(stopAt);
  lfo.start(t0);  lfo.stop(stopAt);
}

/* Start the actual song */
function singHappyBirthday() {
  if (songPlaying) return;
  initAudio();
  actx.resume();

  // reveal stage
  document.getElementById('songStage').classList.add('on');
  document.getElementById('songEnd').classList.remove('on');
  document.body.style.overflow = 'hidden';
  songPlaying = true;

  // reset lyrics visuals
  lyrEls.forEach(row => row.forEach(s => s.className = 'lyr-word'));
  document.querySelectorAll('.lyr-line').forEach(p => p.classList.remove('active'));

  // master fade-in
  const now = actx.currentTime;
  master.gain.cancelScheduledValues(now);
  master.gain.setValueAtTime(0.0001, now);
  master.gain.linearRampToValueAtTime(1, now + 0.8);

  // schedule the melody
  let t = now + 0.55;
  songTimeouts = [];

  SONG.forEach((n, i) => {
    const dur = n.b * BEAT;
    singNote(n.f, t, dur, 0.20);

    // lyrics sync (setTimeout wall-clock)
    const ms = (t - now) * 1000;
    songTimeouts.push(setTimeout(() => {
      document.querySelectorAll('.lyr-line').forEach(p => p.classList.remove('active'));
      const lineEl = document.querySelectorAll('.lyr-line')[n.line];
      if (lineEl) lineEl.classList.add('active');

      // mark previously sung words in this line as 'sung'
      if (lyrEls[n.line]) {
        lyrEls[n.line].forEach((s, wi) => {
          s.classList.remove('now');
          if (wi < n.word) s.classList.add('sung');
        });
        // mark current word as 'now'
        const cur = lyrEls[n.line][n.word];
        if (cur) cur.classList.add('now');
      }
    }, ms));

    // clear 'now' briefly after the note
    songTimeouts.push(setTimeout(() => {
      const cur = lyrEls[n.line] && lyrEls[n.line][n.word];
      if (cur) { cur.classList.remove('now'); cur.classList.add('sung'); }
    }, ms + dur * 1000 * 0.92));

    t += dur;
  });

  // end-of-song celebration
  const totalMs = (t - now) * 1000 + 400;
  songTimeouts.push(setTimeout(() => {
    document.getElementById('songEnd').classList.add('on');
    burst(window.innerWidth / 2, window.innerHeight * 0.42, 170);
    setTimeout(() => burst(window.innerWidth * 0.25, window.innerHeight * 0.35, 60), 200);
    setTimeout(() => burst(window.innerWidth * 0.75, window.innerHeight * 0.42, 60), 380);
    songPlaying = false;
  }, totalMs));
}

function stopSong() {
  songPlaying = false;
  songTimeouts.forEach(clearTimeout);
  songTimeouts = [];
  document.getElementById('songStage').classList.remove('on');
  document.getElementById('songEnd').classList.remove('on');
  document.body.style.overflow = '';
  if (actx && master) {
    const now = actx.currentTime;
    master.gain.cancelScheduledValues(now);
    master.gain.setValueAtTime(master.gain.value, now);
    master.gain.linearRampToValueAtTime(0.0001, now + 0.4);
  }
}

/* ---------------------------------------------------------
   AMBIENT MUSIC (secondary)
--------------------------------------------------------- */
const CHORDS = [
  [220.00, 261.63, 329.63],
  [174.61, 220.00, 261.63],
  [261.63, 329.63, 392.00],
  [196.00, 246.94, 293.66]
];
const MELODY = [440.00, 523.25, 587.33, 659.25, 783.99, 880.00];

function sparkle(freq, t) {
  const o = actx.createOscillator();
  const g = actx.createGain();
  o.type = 'triangle';
  o.frequency.value = freq;
  g.gain.setValueAtTime(0.0001, t);
  g.gain.exponentialRampToValueAtTime(0.05, t + 0.02);
  g.gain.exponentialRampToValueAtTime(0.0001, t + 0.95);
  o.connect(g).connect(master);
  o.start(t); o.stop(t + 1.0);
}

function playBar(idx, t0) {
  const chord = CHORDS[idx % CHORDS.length];
  const dur = 4.3;
  chord.forEach(f => {
    const o = actx.createOscillator();
    const g = actx.createGain();
    o.type = 'sine';
    o.frequency.value = f;
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(0.05, t0 + dur * 0.34);
    g.gain.linearRampToValueAtTime(0.0001, t0 + dur);
    o.connect(g).connect(master);
    o.start(t0); o.stop(t0 + dur + 0.05);
  });
  for (let i = 0; i < 6; i++) {
    if (Math.random() < 0.34) continue;
    sparkle(MELODY[(Math.random() * MELODY.length) | 0], t0 + i * 0.66 + Math.random() * 0.06);
  }
}

function startAmbient() {
  initAudio();
  actx.resume();
  const now = actx.currentTime;
  master.gain.cancelScheduledValues(now);
  master.gain.setValueAtTime(Math.max(master.gain.value, 0.0001), now);
  master.gain.linearRampToValueAtTime(1, now + 2.2);
  let bar = 0;
  const tick = () => {
    if (!ambOn || !actx) return;
    playBar(bar++, actx.currentTime + 0.06);
  };
  tick();
  ambTimer = setInterval(tick, 4000);
  ambOn = true;
}

function stopAmbient() {
  ambOn = false;
  clearInterval(ambTimer);
  ambTimer = null;
  if (actx && master) {
    const now = actx.currentTime;
    master.gain.cancelScheduledValues(now);
    master.gain.setValueAtTime(master.gain.value, now);
    master.gain.linearRampToValueAtTime(0.0001, now + 0.9);
  }
}

function chime() {
  try {
    initAudio();
    actx.resume();
    const now = actx.currentTime;
    [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => {
      const o = actx.createOscillator();
      const g = actx.createGain();
      o.type = 'sine';
      o.frequency.value = f;
      const t = now + i * 0.13;
      g.gain.setValueAtTime(0.0001, t);
      g.gain.exponentialRampToValueAtTime(0.10, t + 0.03);
      g.gain.exponentialRampToValueAtTime(0.0001, t + 0.85);
      o.connect(g).connect(actx.destination);
      o.start(t); o.stop(t + 0.9);
    });
  } catch (e) {}
}

/* ---------------------------------------------------------
   UI LOGIC
--------------------------------------------------------- */
const introEl = document.getElementById('intro');
const mainEl  = document.getElementById('main');
const flashEl = document.getElementById('flash');
const wishEl  = document.getElementById('wish');
const modalEl = document.getElementById('modal');
const musicBtn = document.getElementById('musicBtn');
const candles = Array.from(document.querySelectorAll('.candle'));

let extinguished = 0;
let celebrated = false;

document.getElementById('enterBtn').addEventListener('click', () => {
  flashEl.classList.remove('on');
  void flashEl.offsetWidth;
  flashEl.classList.add('on');
  burst(window.innerWidth / 2, window.innerHeight * 0.42, 130);
  setTimeout(() => {
    introEl.classList.add('gone');
    mainEl.classList.remove('gone');
    window.scrollTo(0, 0);
  }, 260);
});

function extinguish(candle) {
  if (candle.classList.contains('out')) return;
  candle.classList.add('out');
  extinguished++;
  const r = candle.getBoundingClientRect();
  burst(r.left + r.width / 2, r.top + r.height * 0.4, 26);
  if (extinguished >= candles.length && !celebrated) celebrate();
}
function celebrate() {
  celebrated = true;
  wishEl.classList.remove('gone');
  chime();
  const cakeBox = document.querySelector('.cake-box').getBoundingClientRect();
  const cx = cakeBox.left + cakeBox.width / 2;
  const cy = cakeBox.top + cakeBox.height * 0.45;
  burst(cx, cy, 150);
  setTimeout(() => burst(window.innerWidth * 0.22, window.innerHeight * 0.35, 60), 180);
  setTimeout(() => burst(window.innerWidth * 0.78, window.innerHeight * 0.42, 60), 340);
}
candles.forEach(c => c.addEventListener('click', () => extinguish(c)));

document.getElementById('blowBtn').addEventListener('click', () => {
  candles.forEach((c, i) => setTimeout(() => extinguish(c), i * 190));
});

/* Letter */
document.getElementById('letterBtn').addEventListener('click', () => {
  modalEl.classList.add('open');
  document.body.style.overflow = 'hidden';
  const r = document.getElementById('letterBtn').getBoundingClientRect();
  burst(r.left + r.width / 2, r.top, 55);
});
document.getElementById('closeBtn').addEventListener('click', closeLetter);
modalEl.addEventListener('click', e => { if (e.target === modalEl) closeLetter(); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeLetter(); });
function closeLetter() {
  modalEl.classList.remove('open');
  document.body.style.overflow = '';
}

/* Sing button */
document.getElementById('singBtn').addEventListener('click', singHappyBirthday);
document.getElementById('stopSongBtn').addEventListener('click', stopSong);

/* Ambient toggle */
musicBtn.addEventListener('click', () => {
  if (ambOn) {
    stopAmbient();
    musicBtn.textContent = '♫ Ambient music';
  } else {
    try {
      startAmbient();
      musicBtn.textContent = '♫ Pause ambient';
    } catch (e) {
      musicBtn.textContent = 'music unavailable';
    }
  }
});

/* BOOT */
window.addEventListener('resize', resize);
resize();
requestAnimationFrame(drawStars);
requestAnimationFrame(drawConfetti);

})();
</script>
</body>
</html>
"""

components.html(HTML, height=1400, scrolling=True)
