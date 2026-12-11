<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>For Hina ✦</title>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet"/>
<style>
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

/* ---------- background ---------- */
.aurora-wrap{position:fixed;inset:0;z-index:0;pointer-events:none;overflow:hidden;}
.aurora{position:absolute;border-radius:50%;filter:blur(90px);
  opacity:.4;mix-blend-mode:screen;will-change:transform;}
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

main{position:relative;z-index:2;}
.scene{padding:0 20px;}
.gone{display:none!important;}
.wrap{width:min(860px,100%);margin:0 auto;text-align:center;}

/* ---------- intro ---------- */
#intro{
  min-height:100vh;display:flex;align-items:center;justify-content:center;
  overflow:hidden;animation:fadeUp 1.3s cubic-bezier(.2,.8,.2,1) both;
}
.eyebrow{font-size:10px;letter-spacing:6px;text-transform:uppercase;
  color:var(--gold);opacity:.85;margin:0 0 10px;}

.stage{position:relative;display:flex;justify-content:center;margin:0 auto 8px;}
.balloon-svg{
  width:min(200px,52vw);height:auto;overflow:visible;
  filter:drop-shadow(0 26px 60px rgba(226,96,150,.28));
}

/* balloon float */
#floatG{animation:bob 5.6s ease-in-out infinite;}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-16px)}}

/* squash / fall containers */
#fallG,#heartG{
  transform-box:view-box;
  transform-origin:160px 145px;
}

/* impact quiver */
#heartG.hit{animation:quiver .55s cubic-bezier(.36,.07,.19,.97) both;}
@keyframes quiver{
  0%,100%{transform:translate(0,0) rotate(0) scale(1);}
  15%{transform:translate(-6px,3px) rotate(-2.5deg) scale(1.03,.97);}
  32%{transform:translate(6px,-3px) rotate(2.5deg) scale(.97,1.03);}
  50%{transform:translate(-5px,2px) rotate(-1.8deg) scale(1.02,.98);}
  70%{transform:translate(4px,-1px) rotate(1.2deg) scale(.99,1.01);}
  86%{transform:translate(-2px,1px) rotate(-.6deg);}
}

/* deflate */
#fallG.deflate{animation:deflate .95s cubic-bezier(.4,0,.7,1) forwards;}
@keyframes deflate{
  0%{transform:scale(1,1);}
  35%{transform:scale(1.22,.72) rotate(-4deg);}
  70%{transform:scale(1.3,.42) rotate(6deg);}
  100%{transform:scale(1.15,.3) rotate(10deg);}
}

/* fall */
#fallG.falling{animation:fall 1.9s cubic-bezier(.45,0,.85,.55) forwards;}
@keyframes fall{
  0%{transform:translateY(0) rotate(10deg) scale(1.15,.3);opacity:1;}
  18%{transform:translateY(6px) rotate(-6deg) scale(1.18,.26);opacity:1;}
  100%{transform:translateY(520px) rotate(46deg) scale(1.05,.22);opacity:0;}
}

/* arrow */
#arrowG{transform:translate(360px,140px);opacity:0;}
#arrowG.fly{animation:arrowFly .52s cubic-bezier(.5,.02,.75,.55) forwards;}
@keyframes arrowFly{
  0%{transform:translate(360px,140px);opacity:0;}
  12%{opacity:1;}
  100%{transform:translate(78px,140px);opacity:1;}
}
#arrowG.stuck{transform:translate(78px,140px);opacity:1;}

.intro-title{
  font-family:'Cormorant Garamond',serif;font-weight:400;
  font-size:clamp(42px,8.4vw,78px);line-height:.98;margin:8px 0 22px;letter-spacing:-.5px;
}
.intro-title em{
  font-style:italic;
  background:linear-gradient(100deg,#f6aacb,#e9c795 45%,#d5a8ee 90%);
  -webkit-background-clip:text;background-clip:text;color:transparent;
}
.lede{font-size:13px;line-height:2.1;color:var(--ink);letter-spacing:.8px;
  margin:0 0 34px;font-weight:300;}

/* ---------- buttons ---------- */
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
.btn.ghost{background:rgba(255,255,255,.03);}

/* ---------- main ---------- */
#main{padding-top:64px;animation:fadeUp 1.1s cubic-bezier(.2,.8,.2,1) both;}
.tag{font-size:10px;letter-spacing:6px;text-transform:uppercase;
  color:var(--gold);opacity:.9;}
.hero{font-family:'Cormorant Garamond',serif;font-weight:400;
  font-size:clamp(46px,10vw,96px);line-height:.9;letter-spacing:-1.5px;margin:24px 0 20px;}
.hero em{display:block;font-style:italic;
  background:linear-gradient(100deg,#f6aacb,#e9c795 55%,#cfa6ef);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  filter:drop-shadow(0 0 34px rgba(246,170,203,.32));}
.hero-sub{font-size:11px;letter-spacing:2.4px;line-height:2.1;color:var(--ink);font-weight:300;}

.motif-box{width:min(280px,74vw);margin:22px auto 6px;}
.heart-motif{width:100%;height:auto;overflow:visible;}
.motif-float{animation:bob 7s ease-in-out infinite;}

.quote{width:min(560px,100%);margin:22px auto;padding:26px 28px;border-radius:20px;
  border:1px solid rgba(233,199,149,.2);
  background:linear-gradient(140deg,rgba(255,255,255,.055),rgba(255,255,255,.014));
  backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);
  box-shadow:0 24px 70px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.07);}
.quote p{margin:0;font-family:'Cormorant Garamond',serif;font-style:italic;
  font-size:clamp(19px,3.4vw,23px);line-height:1.62;color:#f7e2ec;}

.section-label{font-size:10px;letter-spacing:5px;text-transform:uppercase;
  color:var(--gold);opacity:.9;margin:46px 0 4px;}

/* ---------- cake ---------- */
.cake-box{width:min(300px,80vw);margin:6px auto 2px;position:relative;}
.cake-svg{width:100%;height:auto;overflow:visible;}
.candle{cursor:pointer;}
.flame-g{transform-box:fill-box;transform-origin:center bottom;
  transition:opacity .28s ease,transform .28s ease;}
.candle.out .flame-g{opacity:0;transform:scale(.3) translateY(-6px);}
.candle.out .flame{animation:none;}
.flame{animation:flick .26s ease-in-out infinite alternate;
  transform-box:fill-box;transform-origin:center bottom;}
@keyframes flick{from{transform:scale(1) rotate(-3deg)}to{transform:scale(1.09) rotate(3deg)}}

.smoke circle{opacity:0;fill:#cbc2d8;transform-box:fill-box;transform-origin:center;}
.candle.out .smoke circle{animation:smokeUp 1.9s ease-out forwards;}
.candle.out .smoke circle:nth-child(2){animation-delay:.15s;}
.candle.out .smoke circle:nth-child(3){animation-delay:.3s;}
@keyframes smokeUp{
  0%{opacity:.6;transform:translate(0,0) scale(.55);}
  100%{opacity:0;transform:translate(var(--sx,0px),-42px) scale(2.3);}
}
.cake-hint{font-size:9.5px;letter-spacing:2.6px;text-transform:uppercase;
  color:#8d8298;margin:2px 0 22px;}

.actions{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin:6px auto 0;}

.wish{width:min(520px,100%);margin:22px auto 0;padding:22px 24px;border-radius:18px;
  border:1px solid rgba(246,170,203,.32);
  background:linear-gradient(140deg,rgba(246,170,203,.11),rgba(233,199,149,.05));
  animation:fadeUp .8s cubic-bezier(.2,.8,.2,1) both;}
.wish p{margin:0;font-family:'Cormorant Garamond',serif;font-size:20px;line-height:1.6;color:#fbe6ef;}

.footer{font-size:9px;letter-spacing:4px;text-transform:uppercase;
  color:#7d7288;margin:60px 0 46px;}

/* ---------- song panel ---------- */
#songStage{
  position:fixed;inset:0;z-index:85;display:none;
  align-items:center;justify-content:center;padding:24px;
  background:radial-gradient(circle at 50% 40%,rgba(30,12,44,.9),rgba(5,6,14,.94));
  backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);
}
#songStage.on{display:flex;animation:fadeIn .5s ease both;}
.song-inner{width:min(680px,100%);text-align:center;}
.song-eyebrow{font-size:10px;letter-spacing:6px;text-transform:uppercase;
  color:var(--gold);opacity:.9;margin:0 0 24px;}
.song-title{font-family:'Cormorant Garamond',serif;font-weight:400;
  font-size:clamp(34px,7vw,58px);line-height:1;margin:0 0 8px;letter-spacing:-.5px;}
.song-title em{font-style:italic;
  background:linear-gradient(100deg,#f6aacb,#e9c795 55%,#cfa6ef);
  -webkit-background-clip:text;background-clip:text;color:transparent;}

#lyricsBox{margin:26px 0 12px;}
.lyr-line{font-family:'Cormorant Garamond',serif;font-size:clamp(19px,3.5vw,27px);
  line-height:1.62;margin:0 0 6px;color:rgba(201,192,214,.35);
  transition:color .35s ease;}
.lyr-line.active{color:#f5dce7;}
.lyr-word{display:inline-block;padding:0 3px;border-radius:5px;
  transition:color .22s ease,text-shadow .22s ease,transform .22s ease;}
.lyr-word.sung{color:#fff;text-shadow:0 0 20px rgba(246,170,203,.9);
  transform:translateY(-1px) scale(1.04);}
.lyr-word.now{
  color:#fff;
  background:linear-gradient(100deg,#f6aacb,#e9c795);
  -webkit-background-clip:text;background-clip:text;
  text-shadow:0 0 30px rgba(246,170,203,.95);
  transform:translateY(-3px) scale(1.1);
}

.song-bars{display:flex;gap:4px;justify-content:center;align-items:flex-end;
  height:26px;margin:14px auto 22px;opacity:0;transition:opacity .3s;}
.song-bars.on{opacity:1;}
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
  margin-top:6px;}
.song-end.on{opacity:1;}
.song-controls{margin-top:16px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap;}

/* ---------- letter modal ---------- */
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

/* ---------- fx ---------- */
.flash{position:fixed;inset:0;z-index:70;pointer-events:none;opacity:0;
  background:radial-gradient(circle at 50% 38%,rgba(255,235,245,.92),rgba(246,170,203,0) 62%);}
.flash.on{animation:flash .9s ease-out forwards;}
@keyframes flash{0%{opacity:0}15%{opacity:1}100%{opacity:0}}

.burst-heart{position:fixed;z-index:80;pointer-events:none;line-height:1;
  will-change:transform,opacity;text-shadow:0 0 18px currentColor;
  animation:burstFly var(--d,1.4s) cubic-bezier(.15,.7,.35,1) forwards;}
@keyframes burstFly{
  0%{transform:translate(-50%,-50%) translate(0,0) scale(.3) rotate(0);opacity:0;}
  12%{opacity:1;}
  100%{transform:translate(-50%,-50%) translate(var(--x),var(--y)) scale(var(--s)) rotate(var(--r));opacity:0;}
}

@keyframes fadeUp{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:translateY(0)}}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}
@keyframes unfold{
  from{opacity:0;transform:perspective(900px) rotateX(-18deg) translateY(30px) scale(.94);}
  to{opacity:1;transform:perspective(900px) rotateX(0) translateY(0) scale(1);}
}

@media(max-width:520px){
  #main{padding-top:44px;}
  .quote{padding:20px;}
  .btn{padding:14px 20px;letter-spacing:2.4px;font-size:9px;}
  .eyebrow{letter-spacing:4px;}
  .lyr-line{line-height:1.55;}
  .balloon-svg{width:min(170px,50vw);}
}
</style>
</head>

<body>

<div class="aurora-wrap">
  <div class="aurora a1"></div>
  <div class="aurora a2"></div>
  <div class="aurora a3"></div>
</div>
<canvas id="stars"></canvas>
<div class="flash" id="flash"></div>

<main>

  <!-- ============ INTRO ============ -->
  <section id="intro" class="scene">
    <div class="wrap">
      <p class="eyebrow">A tiny universe · made just for Hina</p>

      <div class="stage">
        <svg class="balloon-svg" viewBox="0 0 320 460" aria-hidden="true">
          <defs>
            <radialGradient id="hgrad" cx="34%" cy="26%" r="78%">
              <stop offset="0%" stop-color="#ffe6f0"/>
              <stop offset="34%" stop-color="#f2799f"/>
              <stop offset="74%" stop-color="#c23c6b"/>
              <stop offset="100%" stop-color="#7a1e43"/>
            </radialGradient>
            <radialGradient id="hglow">
              <stop offset="52%" stop-color="rgba(246,120,165,0)"/>
              <stop offset="100%" stop-color="rgba(246,120,165,.30)"/>
            </radialGradient>
            <linearGradient id="strand" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0%" stop-color="rgba(246,226,194,.9)"/>
              <stop offset="100%" stop-color="rgba(246,226,194,.12)"/>
            </linearGradient>
          </defs>

          <g id="floatG">
            <g id="fallG">

              <!-- string -->
              <path class="string"
                    d="M160,222 C148,252 172,278 160,308 C148,338 172,364 160,394"
                    fill="none" stroke="url(#strand)" stroke-width="1.6"
                    stroke-linecap="round"/>

              <!-- heart balloon -->
              <g id="heartG">
                <circle cx="160" cy="150" r="120" fill="url(#hglow)"/>
                <path class="heart"
                      d="M160,208 C104,166 90,142 90,116 C90,90 110,79 129,79
                         C143,79 155,88 160,101 C165,88 177,79 191,79
                         C210,79 230,90 230,116 C230,142 216,166 160,208 Z"
                      fill="url(#hgrad)"/>
                <ellipse cx="127" cy="112" rx="17" ry="10.5" fill="#fff"
                         opacity=".4" transform="rotate(-30 127 112)"/>
                <ellipse cx="199" cy="194" rx="24" ry="12" fill="#fff"
                         opacity=".07" transform="rotate(20 199 194)"/>
                <!-- knot -->
                <path d="M160,206 L160,222" stroke="#7a1e43" stroke-width="2.6" stroke-linecap="round"/>
                <path d="M151,220 L169,220 L160,234 Z" fill="#8e2451"/>
              </g>

              <!-- arrow -->
              <g id="arrowG">
                <rect x="0" y="-2.6" width="152" height="5.2" rx="2.6" fill="#e9c795"/>
                <rect x="0" y="-1" width="152" height="2" fill="#fff5e6" opacity=".55"/>
                <path d="M0,0 L24,-11 L15,0 L24,11 Z" fill="#fdf1e6"/>
                <path d="M128,-2.6 L152,-16 L144,0 L152,16 L128,2.6 Z" fill="#f6aacb"/>
                <path d="M140,-2.6 L160,-13 L154,0 L160,13 L140,2.6 Z" fill="#e07fa6" opacity=".9"/>
              </g>

            </g>
          </g>
        </svg>
      </div>

      <h1 class="intro-title">Happy<br><em>Birthday</em><br>Hina.</h1>
      <p class="lede">
        Somewhere among all the stars,<br>
        one shines a little brighter tonight.
      </p>
      <button class="btn" id="enterBtn">Release the arrow ✦</button>
    </div>
  </section>

  <!-- ============ MAIN ============ -->
  <section id="main" class="scene gone">
    <div class="wrap">
      <div class="tag">Tonight, the universe celebrates</div>
      <h1 class="hero">Happy Birthday<em>Hina.</em></h1>
      <p class="hero-sub">
        A little universe. A million wishes.<br>
        And one very irreplaceable person.
      </p>

      <!-- heart + arrow motif -->
      <div class="motif-box">
        <svg class="heart-motif" viewBox="0 0 320 320" aria-hidden="true">
          <defs>
            <radialGradient id="mg" cx="34%" cy="26%" r="76%">
              <stop offset="0%" stop-color="#ffe3ee"/>
              <stop offset="38%" stop-color="#f2779f"/>
              <stop offset="100%" stop-color="#8e2f56"/>
            </radialGradient>
            <radialGradient id="mglow">
              <stop offset="50%" stop-color="rgba(246,120,165,0)"/>
              <stop offset="100%" stop-color="rgba(246,120,165,.3)"/>
            </radialGradient>
          </defs>

          <g class="motif-float">
            <circle cx="160" cy="170" r="122" fill="url(#mglow)"/>
            <path d="M160,252 C102,208 86,182 86,154 C86,126 108,114 128,114
                     C143,114 155,124 160,138 C165,124 177,114 192,114
                     C212,114 234,126 234,154 C234,182 218,208 160,252 Z"
                  fill="url(#mg)"/>
            <ellipse cx="126" cy="148" rx="18" ry="11" fill="#fff"
                     opacity=".35" transform="rotate(-30 126 148)"/>

            <g transform="rotate(-15 160 176)">
              <rect x="40" y="172" width="240" height="7" rx="3.5" fill="#e9c795"/>
              <rect x="40" y="174" width="240" height="2" fill="#fff5e6" opacity=".6"/>
              <path d="M40,175.5 L68,163 L58,175.5 L68,188 Z" fill="#fdf1e6"/>
              <path d="M256,172 L280,159 L272,175.5 L280,192 L256,179 Z" fill="#f6aacb"/>
              <path d="M268,172 L294,160 L286,175.5 L294,191 L268,179 Z" fill="#e07fa6" opacity=".9"/>
            </g>
          </g>
        </svg>
      </div>

      <div class="quote">
        <p>“Some people make the world brighter simply by being in it.
           Today, that light is all yours, Hina.”</p>
      </div>

      <div style="margin:26px auto 4px;">
        <button class="btn sing" id="singBtn">🎵 Sing “Happy Birthday” to Hina</button>
      </div>

      <div class="section-label">Make a wish, Hina</div>

      <!-- cake -->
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
            <linearGradient id="candleG" x1="0" y1="0" x2="1" y2="0">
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

          <!-- plate -->
          <ellipse cx="160" cy="272" rx="126" ry="17" fill="url(#plateG)" opacity=".95"/>
          <ellipse cx="160" cy="270" rx="126" ry="15" fill="#ffeef4" opacity=".35"/>

          <!-- bottom tier -->
          <rect x="52" y="182" width="216" height="86" rx="16" fill="url(#tierA)"/>
          <ellipse cx="160" cy="182" rx="108" ry="17" fill="#fff2f7"/>
          <g fill="#fff2f7">
            <circle cx="66" cy="194" r="12"/><circle cx="92" cy="198" r="9"/>
            <circle cx="118" cy="200" r="13"/><circle cx="146" cy="196" r="8"/>
            <circle cx="174" cy="201" r="12"/><circle cx="202" cy="196" r="9"/>
            <circle cx="228" cy="199" r="13"/><circle cx="252" cy="193" r="10"/>
          </g>
          <text x="160" y="240" text-anchor="middle"
                font-family="Cormorant Garamond,serif" font-size="27"
                letter-spacing="3" fill="#fff7f2">HINA ♡</text>

          <!-- top tier -->
          <rect x="94" y="112" width="132" height="74" rx="14" fill="url(#tierB)"/>
          <ellipse cx="160" cy="112" rx="66" ry="12" fill="#fffafc"/>
          <g fill="#fffafc">
            <circle cx="104" cy="120" r="8"/><circle cx="126" cy="123" r="6"/>
            <circle cx="150" cy="121" r="9"/><circle cx="174" cy="124" r="6"/>
            <circle cx="196" cy="120" r="8"/><circle cx="216" cy="122" r="7"/>
          </g>

          <!-- candles -->
          <g class="candle" data-i="0">
            <rect x="119" y="76" width="10" height="40" rx="4" fill="url(#candleG)"/>
            <line x1="124" y1="76" x2="124" y2="68" stroke="#5a3b4a" stroke-width="1.6" stroke-linecap="round"/>
            <g class="flame-g">
              <circle cx="124" cy="60" r="17" fill="url(#flameHalo)"/>
              <path class="flame" d="M124,46 C132,56 135,63 129,68 C125,71 121,69 120,65 C117,59 121,52 124,46 Z" fill="url(#flameG)"/>
            </g>
            <g class="smoke">
              <circle cx="124" cy="66" r="3" style="--sx:-6px"/>
              <circle cx="124" cy="66" r="2.4" style="--sx:7px"/>
              <circle cx="124" cy="66" r="1.8" style="--sx:-2px"/>
            </g>
          </g>

          <g class="candle" data-i="1">
            <rect x="155" y="72" width="10" height="44" rx="4" fill="url(#candleG)"/>
            <line x1="160" y1="72" x2="160" y2="64" stroke="#5a3b4a" stroke-width="1.6" stroke-linecap="round"/>
            <g class="flame-g">
              <circle cx="160" cy="56" r="17" fill="url(#flameHalo)"/>
              <path class="flame" d="M160,42 C168,52 171,59 165,64 C161,67 157,65 156,61 C153,55 157,48 160,42 Z" fill="url(#flameG)"/>
            </g>
            <g class="smoke">
              <circle cx="160" cy="62" r="3" style="--sx:-6px"/>
              <circle cx="160" cy="62" r="2.4" style="--sx:7px"/>
              <circle cx="160" cy="62" r="1.8" style="--sx:-2px"/>
            </g>
          </g>

          <g class="candle" data-i="2">
            <rect x="191" y="76" width="10" height="40" rx="4" fill="url(#candleG)"/>
            <line x1="196" y1="76" x2="196" y2="68" stroke="#5a3b4a" stroke-width="1.6" stroke-linecap="round"/>
            <g class="flame-g">
              <circle cx="196" cy="60" r="17" fill="url(#flameHalo)"/>
              <path class="flame" d="M196,46 C204,56 207,63 201,68 C197,71 193,69 192,65 C189,59 193,52 196,46 Z" fill="url(#flameG)"/>
            </g>
            <g class="smoke">
              <circle cx="196" cy="66" r="3" style="--sx:-6px"/>
              <circle cx="196" cy="66" r="2.4" style="--sx:7px"/>
              <circle cx="196" cy="66" r="1.8" style="--sx:-2px"/>
            </g>
          </g>
        </svg>
      </div>

      <p class="cake-hint" id="cakeHint">Tap each candle to blow it out</p>

      <div class="actions">
        <button class="btn small ghost" id="letterBtn">Read the letter ✉</button>
      </div>

      <div id="wishBox"></div>

      <p class="footer">made with light, stars &amp; a little bit of love</p>
    </div>
  </section>
</main>

<!-- ============ SONG PANEL ============ -->
<div id="songStage">
  <div class="song-inner">
    <p class="song-eyebrow">a song, just for you</p>
    <h2 class="song-title">Happy Birthday, <em>Hina</em></h2>

    <div id="lyricsBox"></div>

    <div class="song-bars" id="songBars">
      <span></span><span></span><span></span><span></span><span></span>
    </div>

    <p class="song-end" id="songEnd">make a wish, Hina ✦</p>

    <div class="song-controls">
      <button class="btn small ghost" id="replayBtn">↺ Play again</button>
      <button class="btn small" id="closeSong">Close</button>
    </div>
  </div>
</div>

<!-- ============ LETTER ============ -->
<div class="modal" id="letterModal">
  <div class="letter">
    <button class="close" id="closeLetter">✕</button>
    <h3>Dear Hina,</h3>
    <p>If I could hand you one thing today, it wouldn't be wrapped in paper.
       It would be the feeling of being completely, unapologetically loved —
       the kind that doesn't ask you to be anything other than exactly who you are.</p>
    <p>You have this quiet way of making ordinary days feel like something worth
       keeping. A conversation, a laugh, a small hello — somehow they all land
       softer because it's you.</p>
    <p>So today the universe is doing what it should: taking a moment, turning
       everything down, and pointing at you. Happy birthday. Thank you for existing
       in the same timeline as me.</p>
    <p class="sign">always, with love ✦</p>
  </div>
</div>

<script>
(function(){
  "use strict";
  var $ = function(s){ return document.querySelector(s); };
  var $$ = function(s){ return Array.prototype.slice.call(document.querySelectorAll(s)); };

  /* ---------------- stars ---------------- */
  var cv = document.getElementById('stars');
  var sctx = cv.getContext('2d');
  var W = 0, H = 0, stars = [];
  function resizeStars(){
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = cv.width = Math.floor(window.innerWidth * dpr);
    H = cv.height = Math.floor(window.innerHeight * dpr);
    cv.style.width = window.innerWidth + 'px';
    cv.style.height = window.innerHeight + 'px';
    stars = [];
    for (var i = 0; i < 150; i++){
      stars.push({
        x: Math.random() * W,
        y: Math.random() * H,
        r: (Math.random() * 1.3 + 0.3) * dpr,
        p: Math.random() * Math.PI * 2,
        s: Math.random() * 0.9 + 0.25
      });
    }
  }
  window.addEventListener('resize', resizeStars);
  resizeStars();

  var tick = 0;
  function drawStars(){
    tick += 0.016;
    sctx.clearRect(0, 0, W, H);
    for (var i = 0; i < stars.length; i++){
      var st = stars[i];
      var a = 0.32 + 0.45 * Math.sin(tick * st.s + st.p);
      sctx.beginPath();
      sctx.arc(st.x, st.y, st.r, 0, Math.PI * 2);
      sctx.fillStyle = 'rgba(255,245,235,' + Math.max(a, 0.05).toFixed(3) + ')';
      sctx.fill();
    }
    requestAnimationFrame(drawStars);
  }
  drawStars();

  /* ---------------- burst hearts ---------------- */
  var CHARS = ['♥','♡','✦','❥','💗','💖','❤'];
  var COLORS = ['#f6aacb','#e9c795','#ffffff','#e07fa6','#f6e2c2','#d5a8ee'];

  function burst(n, cx, cy, power){
    power = power || 1;
    for (var i = 0; i < n; i++){
      var el = document.createElement('span');
      el.className = 'burst-heart';
      el.textContent = CHARS[Math.floor(Math.random() * CHARS.length)];

      var ang = Math.random() * Math.PI * 2;
      var dist = (55 + Math.random() * 170) * power;

      el.style.setProperty('--x', (Math.cos(ang) * dist).toFixed(1) + 'px');
      el.style.setProperty('--y', (Math.sin(ang) * dist + 120 * power).toFixed(1) + 'px');
      el.style.setProperty('--s', (0.5 + Math.random() * 1.1).toFixed(2));
      el.style.setProperty('--r', (Math.random() * 720 - 360).toFixed(0) + 'deg');
      el.style.setProperty('--d', (1.1 + Math.random() * 1.2).toFixed(2) + 's');

      el.style.left = cx + 'px';
      el.style.top = cy + 'px';
      el.style.fontSize = (12 + Math.random() * 18).toFixed(0) + 'px';
      el.style.color = COLORS[Math.floor(Math.random() * COLORS.length)];

      document.body.appendChild(el);
      (function(node){
        setTimeout(function(){ if (node.parentNode) node.parentNode.removeChild(node); }, 2600);
      })(el);
    }
  }

  /* ---------------- audio ---------------- */
  var audioCtx = null;
  function ensureAudio(){
    if (!audioCtx){
      var AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return null;
      audioCtx = new AC();
    }
    if (audioCtx.state === 'suspended') audioCtx.resume();
    return audioCtx;
  }

  var FREQ = {
    'G4':392.00, 'A4':440.00, 'B4':493.88, 'C5':523.25,
    'D5':587.33, 'E5':659.25, 'F5':698.46, 'G5':783.99
  };

  function playNote(freq, when, dur){
    var ctx = ensureAudio();
    if (!ctx) return;

    var osc = ctx.createOscillator();
    var gain = ctx.createGain();
    osc.type = 'triangle';
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(0.0001, when);
    gain.gain.exponentialRampToValueAtTime(0.20, when + 0.025);
    gain.gain.exponentialRampToValueAtTime(0.0001, when + dur * 0.96);
    osc.connect(gain);
    gain.connect(ctx.destination);
    osc.start(when);
    osc.stop(when + dur + 0.05);

    var o2 = ctx.createOscillator();
    var g2 = ctx.createGain();
    o2.type = 'sine';
    o2.frequency.value = freq * 2;
    g2.gain.setValueAtTime(0.0001, when);
    g2.gain.exponentialRampToValueAtTime(0.045, when + 0.03);
    g2.gain.exponentialRampToValueAtTime(0.0001, when + dur * 0.7);
    o2.connect(g2);
    g2.connect(ctx.destination);
    o2.start(when);
    o2.stop(when + dur + 0.05);
  }

  /* ---------------- intro: arrow sequence ---------------- */
  var intro    = $('#intro');
  var main     = $('#main');
  var enterBtn = $('#enterBtn');
  var arrowG   = $('#arrowG');
  var heartG   = $('#heartG');
  var fallG    = $('#fallG');
  var floatG   = $('#floatG');
  var flash    = $('#flash');

  var busy = false;

  function heartCenter(){
    var r = heartG.getBoundingClientRect();
    return { x: r.left + r.width / 2, y: r.top + r.height / 2 };
  }

  function shoot(){
    if (busy) return;
    busy = true;
    enterBtn.style.pointerEvents = 'none';
    enterBtn.textContent = '✦';
    ensureAudio();

    // 1. arrow flies
    arrowG.classList.add('fly');

    // 2. impact
    setTimeout(function(){
      arrowG.classList.remove('fly');
      arrowG.classList.add('stuck');

      flash.classList.add('on');
      setTimeout(function(){ flash.classList.remove('on'); }, 950);

      heartG.classList.add('hit');
      floatG.style.animationPlayState = 'paused';

      var c = heartCenter();
      burst(26, c.x, c.y, 1);
      setTimeout(function(){ burst(14, c.x, c.y + 20, 0.7); }, 260);

      // 3. deflate
      setTimeout(function(){
        heartG.classList.remove('hit');
        fallG.classList.add('deflate');
      }, 520);

      // 4. fall
      setTimeout(function(){
        fallG.classList.remove('deflate');
        fallG.classList.add('falling');
        floatG.style.animation = 'none';

        var c2 = heartCenter();
        burst(12, c2.x, c2.y + 40, 0.8);

        // 5. reveal main
        setTimeout(function(){
          intro.classList.add('gone');
          main.classList.remove('gone');
          window.scrollTo(0, 0);
        }, 1000);
      }, 1500);

    }, 480);
  }

  enterBtn.addEventListener('click', shoot);

  /* ---------------- candles ---------------- */
  var candles = $$('.candle');
  var outCount = 0;
  var wishBox = $('#wishBox');
  var cakeHint = $('#cakeHint');

  candles.forEach(function(c){
    c.addEventListener('click', function(){
      if (c.classList.contains('out')) return;
      c.classList.add('out');
      outCount++;

      var r = c.getBoundingClientRect();
      burst(6, r.left + r.width / 2, r.top + r.height * 0.3, 0.5);

      if (outCount === candles.length){
        cakeHint.textContent = 'all candles out ✦';
        setTimeout(function(){
          wishBox.innerHTML =
            '<div class="wish"><p>Wish made. And honestly, Hina — ' +
            'whatever you just wished for, you deserve it. All of it.</p></div>';
          var r2 = cakeHint.getBoundingClientRect();
          burst(24, window.innerWidth / 2, r2.top - 30, 1.1);
        }, 500);
      }
    });
  });

  /* ---------------- letter ---------------- */
  var letterModal = $('#letterModal');
  $('#letterBtn').addEventListener('click', function(){
    letterModal.classList.add('open');
  });
  $('#closeLetter').addEventListener('click', function(){
    letterModal.classList.remove('open');
  });
  letterModal.addEventListener('click', function(e){
    if (e.target === letterModal) letterModal.classList.remove('open');
  });

  /* ---------------- song ---------------- */
  var SONG = [
    [ {w:'Happy',    n:['G4','G4'], d:[0.5,0.5]},
      {w:'birthday', n:['A4','G4'], d:[1,1]},
      {w:'to',       n:['C5'],      d:[1]},
      {w:'you',      n:['B4'],      d:[2]} ],
    [ {w:'Happy',    n:['G4','G4'], d:[0.5,0.5]},
      {w:'birthday', n:['A4','G4'], d:[1,1]},
      {w:'to',       n:['D5'],      d:[1]},
      {w:'you',      n:['C5'],      d:[2]} ],
    [ {w:'Happy',    n:['G4','G4'], d:[0.5,0.5]},
      {w:'birthday', n:['G5','E5'], d:[1,1]},
      {w:'dear',     n:['C5'],      d:[1]},
      {w:'Hina',     n:['D5','C5'], d:[1,1]} ],
    [ {w:'Happy',    n:['F5','F5'], d:[0.5,0.5]},
      {w:'birthday', n:['E5','C5'], d:[1,1]},
      {w:'to',       n:['D5'],      d:[1]},
      {w:'you',      n:['C5'],      d:[2]} ]
  ];

  var BEAT = 0.5;        // seconds per beat
  var LEAD = 0.45;       // delay before music starts

  var lyricsBox = $('#lyricsBox');
  var songBars  = $('#songBars');
  var songEnd   = $('#songEnd');
  var songStage = $('#songStage');

  var wordEls = [];      // [line][word] DOM refs
  var timers = [];

  function buildLyrics(){
    lyricsBox.innerHTML = '';
    wordEls = [];
    SONG.forEach(function(line, li){
      var p = document.createElement('p');
      p.className = 'lyr-line';
      var refs = [];
      line.forEach(function(wd, wi){
        var span = document.createElement('span');
        span.className = 'lyr-word';
        span.textContent = wd.w;
        if (wi < line.length - 1) span.textContent += ' ';
        p.appendChild(span);
        refs.push(span);
      });
      lyricsBox.appendChild(p);
      wordEls.push(refs);
    });
  }
  buildLyrics();

  function clearTimers(){
    timers.forEach(function(t){ clearTimeout(t); });
    timers = [];
  }

  function resetLyrics(){
    $$('.lyr-word').forEach(function(el){
      el.classList.remove('now', 'sung');
    });
    $$('.lyr-line').forEach(function(el){
      el.classList.remove('active');
    });
    songEnd.classList.remove('on');
    songBars.classList.remove('on');
  }

  function playSong(){
    clearTimers();
    resetLyrics();
    buildLyrics();

    var ctx = ensureAudio();
    var t0 = (ctx ? ctx.currentTime : 0) + LEAD;
    var beatCursor = 0;
    var pending = [];

    SONG.forEach(function(line, li){
      line.forEach(function(wd, wi){
        var startBeat = beatCursor;
        wd.n.forEach(function(note, k){
          pending.push({ freq: FREQ[note], start: beatCursor, dur: wd.d[k] });
          beatCursor += wd.d[k];
        });
        // schedule word highlight
        var startMs = (startBeat * BEAT) * 1000 + LEAD * 1000;
        var endMs   = (beatCursor * BEAT) * 1000 + LEAD * 1000;
        (function(li2, wi2, sMs, eMs){
          timers.push(setTimeout(function(){
            var el = wordEls[li2][wi2];
            if (!el) return;
            el.classList.add('now');
            el.parentNode.classList.add('active');
          }, sMs));
          timers.push(setTimeout(function(){
            var el = wordEls[li2][wi2];
            if (!el) return;
            el.classList.remove('now');
            el.classList.add('sung');
          }, eMs));
        })(li, wi, startMs, endMs);
      });
    });

    // play notes
    if (ctx){
      pending.forEach(function(p){
        playNote(p.freq, t0 + p.start * BEAT, p.dur * BEAT);
      });
    }

    songBars.classList.add('on');
    var totalMs = (beatCursor * BEAT) * 1000 + LEAD * 1000;
    timers.push(setTimeout(function(){
      songBars.classList.remove('on');
      songEnd.classList.add('on');
      burst(16, window.innerWidth / 2, window.innerHeight * 0.42, 1);
    }, totalMs + 400));
  }

  $('#singBtn').addEventListener('click', function(){
    songStage.classList.add('on');
    playSong();
  });

  $('#replayBtn').addEventListener('click', function(){
    playSong();
  });

  $('#closeSong').addEventListener('click', function(){
    songStage.classList.remove('on');
    clearTimers();
    resetLyrics();
  });

  /* ---------------- keyboard ---------------- */
  document.addEventListener('keydown', function(e){
    if (e.key === 'Escape'){
      songStage.classList.remove('on');
      letterModal.classList.remove('open');
      clearTimers();
      resetLyrics();
    }
  });

})();
</script>
</body>
</html>
