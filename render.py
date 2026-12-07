#!/usr/bin/env python3
"""news.json -> dashboard.html (세상돌아가는 판세 - 종이 경제지 톤 에디토리얼 대시보드, 2026-12 리뉴얼)."""
import html
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from string import Template
from fortune import render_fortune_html

KST = timezone(timedelta(hours=9))
HERE = Path(__file__).parent

PAGE = Template(r"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>세상돌아가는 판세</title>
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover, maximum-scale=5">
<meta name="description" content="주요 산업·경제 뉴스와 금·은·비트코인 시세, 환율을 30분마다 모으는 대시보드">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="세상돌아가는 판세">
<meta name="theme-color" content="#F5F3EE" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0C0D10" media="(prefers-color-scheme: dark)">
<link rel="manifest" href="/manifest.json">
<link rel="apple-touch-icon" href="/icon.svg">
<link rel="icon" type="image/svg+xml" href="/icon.svg">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@600;700;800&display=swap">
<script>
(function(){
  try {
    var saved = localStorage.getItem("panse-theme");
    if (saved) document.documentElement.setAttribute("data-theme", saved);
  } catch(e){}
})();
</script>
<style>
/* =========================================================
   판세 2026-12 리뉴얼 — 종이 위의 경제지(에디토리얼) 톤
   색은 잉크 한 가지 + 주제별 점 색만 쓴다.
   ========================================================= */
:root, :root[data-theme="light"]{
$LIGHT_VARS
$SWATCH_LIGHT
}
@media (prefers-color-scheme: dark){
  :root:not([data-theme="light"]){
$DARK_VARS
$SWATCH_DARK
  }
}
:root[data-theme="dark"]{
$DARK_VARS
$SWATCH_DARK
}
$TOPIC_CLASSES

*{box-sizing:border-box; -webkit-tap-highlight-color:transparent}
html{scroll-padding-top:110px}
body{margin:0; background:var(--ground); color:var(--ink); font-size:15px; line-height:1.6; min-height:100vh;
  font-family:"Pretendard Variable",Pretendard,-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Segoe UI",system-ui,sans-serif;
  letter-spacing:-.012em; -webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility;
  word-break:keep-all; overflow-wrap:anywhere; font-feature-settings:"ss06"}
a{color:inherit; text-decoration:none}
button{font:inherit; color:inherit; border:0; background:transparent; letter-spacing:inherit}
:focus-visible{outline:2px solid var(--ink); outline-offset:3px; border-radius:6px}
::selection{background:var(--ink); color:var(--ground)}
.hidden{display:none !important}
.hl{font-family:"Noto Serif KR","Nanum Myeongjo",Georgia,serif; letter-spacing:-.03em}
.b-title,.row-title,.f-title,.brief-title{text-wrap:pretty}
.tnum{font-variant-numeric:tabular-nums}
svg.i{width:16px; height:16px; flex:none; stroke:currentColor; fill:none; stroke-width:1.7; stroke-linecap:round; stroke-linejoin:round}

/* ---------- 상단 고정 막대 ---------- */
.top{position:sticky; top:0; z-index:40; background:var(--nav);
  backdrop-filter:saturate(160%) blur(20px); -webkit-backdrop-filter:saturate(160%) blur(20px);
  border-bottom:1px solid var(--hairline)}
.top-main{max-width:1240px; margin:0 auto; padding:0 28px; height:54px; display:flex; align-items:center; gap:14px; justify-content:space-between}
.top-left{display:flex; align-items:center; gap:12px; min-width:0}
.brand{display:inline-flex; align-items:center; gap:9px; white-space:nowrap}
.brand-mark{width:22px; height:22px; border-radius:6px; background:var(--ink); color:var(--ground);
  display:grid; place-items:center; flex:none}
.brand-mark svg{width:14px; height:14px; stroke:currentColor; fill:none; stroke-width:2.2; stroke-linecap:round; stroke-linejoin:round}
.brand-badge{font-size:14px; font-weight:800; letter-spacing:.16em; color:var(--ink)}
.brand-live{display:inline-flex; align-items:center; gap:6px; font-size:10.5px; font-weight:700;
  letter-spacing:.12em; color:var(--ink-3); padding-left:12px; border-left:1px solid var(--hairline)}
.dot-live{width:6px; height:6px; border-radius:50%; background:var(--live); box-shadow:0 0 0 3px var(--live-halo); flex:none}
@media (prefers-reduced-motion: no-preference){
  .dot-live{animation:pulse 2.4s ease-in-out infinite}
  @keyframes pulse{0%,100%{box-shadow:0 0 0 3px var(--live-halo)}50%{box-shadow:0 0 0 6px transparent}}
}
.nav-new{display:none; align-items:center; gap:6px; font-size:11.5px; font-weight:650;
  color:var(--breaking); background:var(--breaking-bg); padding:3px 10px; border-radius:980px; white-space:nowrap}
.nav-new.show{display:inline-flex}
.top-right{display:flex; align-items:center; gap:6px; flex:none}
.stamp{font-size:12px; color:var(--ink-3); font-variant-numeric:tabular-nums; display:flex; align-items:center; gap:5px; white-space:nowrap; margin-right:6px}
.stamp-time{font-weight:650; color:var(--ink)}
.stamp-late{display:none}
.stamp.is-late, .stamp.is-late .stamp-time{color:var(--breaking)}
.stamp.is-late .stamp-late{display:inline; font-weight:650}
.brand-live.is-late{color:var(--breaking)}
.brand-live.is-late .dot-live{background:var(--breaking); box-shadow:none; animation:none}
.icon-btn{width:36px; height:36px; display:grid; place-items:center; border-radius:10px; cursor:pointer;
  color:var(--ink-2); transition:background .15s ease, color .15s ease}
.icon-btn:hover{background:var(--tint); color:var(--ink)}
.icon-btn svg{width:18px; height:18px; stroke:currentColor; fill:none; stroke-width:1.7; stroke-linecap:round; stroke-linejoin:round}

/* 시세 띠 */
.metals-ribbon{border-top:1px solid var(--hairline-2); overflow-x:auto; scrollbar-width:none}
.metals-ribbon::-webkit-scrollbar{display:none}
.metals-in{max-width:1240px; margin:0 auto; padding:0 28px; height:38px; display:flex; align-items:center}
.metals{display:flex; align-items:center; font-variant-numeric:tabular-nums; flex-wrap:nowrap}
.metal-row{display:flex; align-items:center; flex-shrink:0}
.metal-row + .metal-row{margin-left:0}
.metal{display:inline-flex; align-items:baseline; gap:7px; font-size:12.5px; white-space:nowrap; padding:0 16px;
  border-left:1px solid var(--hairline)}
.metal-row:first-child .metal:first-child{padding-left:0; border-left:0}
.m-label{color:var(--ink-3); font-weight:500; font-size:11.5px}
.m-value{color:var(--ink); font-weight:650; letter-spacing:-.01em}
.m-chg{font-size:11px; font-weight:650}
.m-chg.up{color:var(--up)}
.m-chg.down{color:var(--down)}
.m-chg.flat{color:var(--ink-3)}

/* ---------- 본문 ---------- */
main{max-width:1240px; margin:0 auto; padding:0 28px calc(80px + env(safe-area-inset-bottom))}

/* 제호 */
.masthead{padding:30px 0 26px; border-bottom:3px double var(--rule)}
.dateline{display:flex; align-items:center; gap:10px; flex-wrap:wrap; font-size:12px; color:var(--ink-2);
  font-variant-numeric:tabular-nums; padding-bottom:14px; margin-bottom:22px; border-bottom:1px solid var(--hairline)}
.dateline b{color:var(--ink); font-weight:650}
.dl-dot{width:3px; height:3px; border-radius:50%; background:var(--ink-3)}
.dl-right{margin-left:auto; color:var(--ink-3)}
.masthead-in{display:flex; align-items:flex-end; gap:28px; flex-wrap:wrap; justify-content:space-between}
.masthead-lead{flex:1 1 520px; min-width:0}
.wordmark{font-family:"Noto Serif KR",Georgia,serif; font-size:clamp(40px, 5.6vw, 68px); font-weight:800;
  letter-spacing:-.045em; line-height:1.02; margin:0}
.wordmark a{transition:opacity .15s ease}
.wordmark a:hover{opacity:.8}
.wordmark-sub{margin:14px 0 0; font-size:13.5px; color:var(--ink-2); line-height:1.7; max-width:720px}
.masthead-meta{display:flex; gap:10px; flex-wrap:wrap}

/* 운세·청약 바로가기 */
.svc{display:inline-flex; align-items:center; gap:12px; min-width:220px; text-align:left; cursor:pointer;
  background:var(--surface); border:1px solid var(--hairline); border-radius:14px; padding:11px 16px 11px 12px;
  transition:border-color .2s ease, transform .2s cubic-bezier(.2,.8,.2,1), box-shadow .2s ease}
.svc:hover{border-color:var(--ink-3); transform:translateY(-1px); box-shadow:var(--shadow-hover)}
.svc:active{transform:scale(.98)}
.svc-ico{width:36px; height:36px; border-radius:10px; display:grid; place-items:center; flex:none;
  color:var(--svc); background:color-mix(in srgb, var(--svc) 12%, transparent)}
.svc-ico svg{width:18px; height:18px; stroke:currentColor; fill:none; stroke-width:1.7; stroke-linecap:round; stroke-linejoin:round}
.fortune-banner-btn{--svc:var(--violet)}
.apt-banner-btn{--svc:var(--teal)}
.fb-text{display:flex; flex-direction:column; gap:1px; min-width:0; flex:1}
.fb-title,.ab-title{font-size:13.5px; font-weight:700; color:var(--ink)}
.fb-sub{font-size:12px; color:var(--ink-2); font-variant-numeric:tabular-nums}
.fb-sub b{color:var(--breaking); font-weight:700}
.svc-arrow{color:var(--ink-3); transition:transform .2s ease, color .2s ease}
.svc:hover .svc-arrow{transform:translateX(2px); color:var(--ink)}

/* 주제 탭 */
.topic-nav{display:flex; gap:26px; margin:0 0 34px; border-bottom:1px solid var(--hairline);
  overflow-x:auto; scrollbar-width:none; white-space:nowrap}
.topic-nav::-webkit-scrollbar{display:none}
.m-btn{flex:none; display:inline-flex; align-items:baseline; gap:4px; cursor:pointer;
  border-bottom:2px solid transparent; margin-bottom:-1px; color:var(--ink-3); font-size:14.5px; font-weight:550;
  padding:15px 0 13px; transition:color .15s ease, border-color .15s ease}
.m-btn:hover{color:var(--ink)}
.m-link{color:var(--ink-2)}
.m-btn .swatch{display:none}
.m-btn .n{font-size:10px; font-weight:700; color:var(--breaking); font-variant-numeric:tabular-nums; position:relative; top:-5px}
.m-btn[aria-selected="true"]{color:var(--ink); font-weight:700; border-bottom-color:var(--ink)}

/* 검색 */
.search-bar{margin:-10px 0 28px}
.search-in{display:flex; align-items:center; gap:12px; background:var(--surface); border:1px solid var(--hairline);
  border-radius:14px; padding:13px 18px; transition:border-color .2s ease, box-shadow .2s ease}
.search-in:focus-within{border-color:var(--ink); box-shadow:0 0 0 4px var(--tint)}
.search-icon{width:18px; height:18px; color:var(--ink-3); flex:none}
.search-input{flex:1; border:0; background:transparent; font:inherit; font-size:15px; color:var(--ink); outline:none}
.search-input::placeholder{color:var(--ink-3)}
.search-input::-webkit-search-cancel-button{display:none}
.search-kbd{font-size:11px; font-weight:600; color:var(--ink-3); border:1px solid var(--hairline); padding:2px 7px; border-radius:6px}
.search-clear{color:var(--ink-3); cursor:pointer; padding:2px 8px; border-radius:6px}
.search-clear:hover{color:var(--ink); background:var(--tint)}
#search-section{margin-bottom:34px}

/* 섹션 머리 (신문 지면 머리처럼 굵은 선 위에 제목) */
.sec-head,.zone-head{display:flex; align-items:baseline; gap:12px; flex-wrap:wrap;
  border-top:2px solid var(--rule); padding-top:12px; margin:0 0 16px}
.sec-title,.zone-title{margin:0; font-size:17px; font-weight:750; letter-spacing:-.025em; color:var(--ink);
  display:inline-flex; align-items:center; gap:8px}
.sec-note,.zone-note{font-size:12.5px; color:var(--ink-3)}
.zone-head.is-breaking .zone-title::before{content:""; width:7px; height:7px; border-radius:50%; background:var(--breaking);
  box-shadow:0 0 0 3px var(--breaking-bg)}

/* ---------- 오늘의 판세 6 ---------- */
.brief{margin-bottom:46px}
.brief .sec-head{border-top:0; padding-top:0}
.brief-copy{margin-left:auto; display:inline-flex; align-items:center; gap:6px; font-size:12.5px; font-weight:600;
  color:var(--ink-2); padding:6px 10px; border-radius:8px; cursor:pointer; transition:background .15s ease, color .15s ease}
.brief-copy:hover{background:var(--tint); color:var(--ink)}
.brief-grid{display:grid; grid-template-columns:1.18fr 1fr; grid-template-rows:repeat(5, auto);
  background:var(--surface); border:1px solid var(--hairline); border-radius:18px; overflow:hidden}
.brief-item{display:flex; gap:16px; padding:15px 24px 15px 22px; position:relative; transition:background .15s ease; align-items:flex-start}
.brief-item:hover{background:var(--tint)}
.brief-item:not(:first-child){grid-column:2}
.brief-item:nth-child(n+3){border-top:1px solid var(--hairline-2)}
.brief-num{font-size:12px; font-weight:700; color:var(--ink-3); font-variant-numeric:tabular-nums; padding-top:3px; width:18px; flex:none}
.brief-body{display:flex; flex-direction:column; gap:4px; min-width:0}
.brief-meta{display:flex; align-items:center; gap:8px}
.brief-tag{display:inline-flex; align-items:center; gap:6px; font-size:11.5px; font-weight:650; color:var(--ink-2)}
.brief-tag .swatch,.f-tag .swatch,.b-tag .swatch,.detail-name .swatch{width:6px; height:6px; border-radius:50%; background:var(--accent); flex:none}
.brief-title{font-size:15px; font-weight:600; line-height:1.5; color:var(--ink);
  display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical; overflow:hidden}
.brief-item:hover .brief-title{text-decoration:underline; text-decoration-thickness:1px; text-underline-offset:3px}
.brief-foot{display:flex; gap:6px; font-size:11.5px; color:var(--ink-3); font-variant-numeric:tabular-nums}
.brief-item:not(:first-child) .brief-body{display:grid; grid-template-columns:auto 1fr; column-gap:10px; row-gap:4px; align-items:center}
.brief-item:not(:first-child) .brief-meta{grid-column:1; grid-row:1}
.brief-item:not(:first-child) .brief-foot{grid-column:2; grid-row:1}
.brief-item:not(:first-child) .brief-foot::before{content:"·"; opacity:.5; margin-right:4px}
.brief-item:not(:first-child) .brief-title{grid-column:1 / -1; grid-row:2}
/* 1번은 크게: 왼쪽 칸 전체를 차지하는 머릿기사 */
.brief-item:first-child{grid-row:1 / span 5; grid-column:1; flex-direction:column; align-items:stretch; gap:18px; padding:30px 32px 28px;
  border-right:1px solid var(--hairline); justify-content:space-between;
  background:linear-gradient(160deg, color-mix(in srgb, var(--accent) 9%, var(--surface)) 0%, var(--surface) 70%)}
.brief-item:first-child .brief-num{font-family:"Noto Serif KR",Georgia,serif; font-size:56px; font-weight:800; line-height:.9;
  color:var(--accent); width:auto; padding:0; letter-spacing:-.04em; opacity:.9}
.brief-item:first-child .brief-body{gap:12px; margin-top:auto}
.brief-item:first-child .brief-tag{font-size:12.5px}
.brief-item:first-child .brief-title{font-family:"Noto Serif KR",Georgia,serif; font-size:clamp(23px, 2.5vw, 31px); font-weight:700;
  line-height:1.38; letter-spacing:-.035em; -webkit-line-clamp:4}
.brief-item:first-child .brief-foot{font-size:12.5px}
.brief-item:first-child .brief-foot::after{content:"기사 읽기 →"; margin-left:auto; color:var(--ink); font-weight:650}

/* ---------- 2열 지면 ---------- */
.editorial-grid{display:grid; grid-template-columns:1fr; gap:44px}
@media (max-width:959px){
  .editorial-grid{display:flex; flex-direction:column; gap:40px}
  .grid-side{order:1}
  .grid-main{order:2}
}
@media (min-width:960px){
  .editorial-grid{grid-template-columns:minmax(0,1fr) 380px; gap:40px; align-items:start}
  .grid-side{position:sticky; top:112px}
}
@media (min-width:1160px){
  .editorial-grid{grid-template-columns:minmax(0,1fr) 400px; gap:48px}
}
.grid-main,.grid-side{display:flex; flex-direction:column; gap:40px; min-width:0}
.section-block{display:flex; flex-direction:column}

/* 카드 공통 */
.card{background:var(--surface); border:1px solid var(--hairline); border-radius:18px; overflow:hidden}
.card-head{display:flex; align-items:center; gap:10px; padding:14px 22px; border-bottom:1px solid var(--hairline)}
.eyebrow{font-size:12px; font-weight:650; color:var(--ink-2)}
.sep{opacity:.5}

/* 속보 (오른쪽) */
.b-list{list-style:none; margin:0; padding:0}
.b-list li + li{border-top:1px solid var(--hairline-2)}
.b-item{display:flex; flex-direction:column; gap:7px; padding:15px 20px; transition:background .15s ease}
.b-item:hover{background:var(--tint)}
.b-title{font-size:14.5px; font-weight:600; line-height:1.5;
  display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical; overflow:hidden}
.b-item:hover .b-title{text-decoration:underline; text-decoration-thickness:1px; text-underline-offset:3px}
.b-list li:first-child .b-item{padding:20px 20px 18px}
.b-list li:first-child .b-title{font-family:"Noto Serif KR",Georgia,serif; font-size:18px; font-weight:700; line-height:1.45; letter-spacing:-.03em; -webkit-line-clamp:4}
.b-tag-wrap{display:flex; align-items:center; gap:7px; flex-wrap:wrap; font-size:11.5px; color:var(--ink-3)}
.b-tag,.f-tag{display:inline-flex; align-items:center; gap:6px; font-size:11.5px; font-weight:600; color:var(--ink-2); white-space:nowrap}
.b-src,.f-src{font-size:11.5px; color:var(--ink-3); max-width:110px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap}
.b-time,.f-time{font-size:11.5px; color:var(--ink-3); font-variant-numeric:tabular-nums; white-space:nowrap}
.bm-btn{display:none}

/* 실시간 흐름 (왼쪽) */
.feed{list-style:none; margin:0; padding:0}
.feed li + li{border-top:1px solid var(--hairline-2)}
.f-row{display:grid; grid-template-columns:62px minmax(0,1fr) auto; align-items:baseline; gap:16px; padding:14px 22px;
  transition:background .15s ease}
.f-row:hover{background:var(--tint)}
.f-row .f-time{grid-column:1; font-weight:500}
.f-title{grid-column:2; font-size:15px; font-weight:550; line-height:1.55; color:var(--ink);
  overflow:hidden; text-overflow:ellipsis; white-space:nowrap}
.f-row:hover .f-title{text-decoration:underline; text-decoration-thickness:1px; text-underline-offset:3px}
.f-meta-wrap{grid-column:3; display:flex; align-items:center; gap:10px; justify-content:flex-end}
.f-meta-wrap .sep{display:none}
.more{display:flex; align-items:center; justify-content:center; gap:6px; width:100%; padding:15px; border-top:1px solid var(--hairline);
  color:var(--ink); font-size:13.5px; font-weight:650; cursor:pointer; transition:background .15s ease}
.more:hover{background:var(--tint)}

/* 인기 종목 */
.stocks-tabs{display:flex; margin:12px 12px 4px; padding:3px; gap:3px; background:var(--tint); border-radius:10px}
.s-tab-btn{flex:1; padding:7px 10px; font-size:12.5px; font-weight:600; color:var(--ink-3); border-radius:8px; cursor:pointer;
  transition:all .15s ease}
.s-tab-btn:hover{color:var(--ink)}
.s-tab-btn.active{background:var(--surface-solid); color:var(--ink); font-weight:700; box-shadow:0 1px 2px rgba(0,0,0,.08), 0 0 0 1px var(--hairline-2)}
.stocks-list{list-style:none; margin:0; padding:4px 0 6px}
.stock-item{transition:background .15s ease}
.stock-item:hover{background:var(--tint)}
.stock-link{display:flex; align-items:center; gap:12px; padding:10px 20px; font-size:14px; line-height:1.2}
.stock-rank{font-size:12px; font-weight:700; color:var(--ink-3); font-variant-numeric:tabular-nums; width:18px; flex:none}
.stock-rank.r-1,.stock-rank.r-2,.stock-rank.r-3{color:var(--ink)}
.stock-name{flex:1; min-width:0; font-weight:600; color:var(--ink); overflow:hidden; text-overflow:ellipsis; white-space:nowrap}
.stock-price{font-size:13.5px; font-weight:600; color:var(--ink); font-variant-numeric:tabular-nums; white-space:nowrap; flex:none}
.stock-chg{font-size:12px; font-weight:650; font-variant-numeric:tabular-nums; min-width:64px; text-align:right; white-space:nowrap; flex:none}
.stock-chg.up{color:var(--up)}
.stock-chg.down{color:var(--down)}
.stock-chg.flat{color:var(--ink-3)}

/* ---------- 주제별 상세 ---------- */
.detail{margin-top:4px}
.detail-head{display:flex; align-items:center; gap:18px; padding:26px 28px 20px; border-bottom:1px solid var(--hairline); flex-wrap:wrap;
  background:linear-gradient(180deg, color-mix(in srgb, var(--accent, var(--ink)) 7%, var(--surface)) 0%, var(--surface) 100%)}
.detail-name{display:flex; align-items:center; gap:12px; font-size:30px; font-weight:800; letter-spacing:-.04em}
.detail-name .swatch{width:10px; height:10px}
.detail-stat{font-size:12.5px; color:var(--ink-3)}
.detail-stat b{font-size:15px; font-weight:700; color:var(--ink); font-variant-numeric:tabular-nums; margin-right:2px}
.pin-toggle{margin-left:auto; font-size:12.5px; font-weight:600; padding:7px 14px; border-radius:980px; border:1px solid var(--hairline);
  cursor:pointer; transition:all .15s ease}
.pin-toggle:hover{border-color:var(--ink-3)}
.pin-toggle.pinned{background:var(--ink); color:var(--ground); border-color:var(--ink)}
.d-list{list-style:none; margin:0; padding:0; display:grid; grid-template-columns:repeat(auto-fill,minmax(340px,1fr))}
.group{grid-column:1/-1; padding:22px 28px 8px; font-size:12px; font-weight:700; letter-spacing:.02em; color:var(--ink);
  display:flex; align-items:center; gap:12px}
.group::after{content:""; flex:1; height:1px; background:var(--hairline)}
.d-item{position:relative}
.row{display:block; padding:12px 28px 16px; height:100%; transition:background .15s ease}
.row:hover{background:var(--tint)}
.row-title{font-size:15px; font-weight:600; line-height:1.55; display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical; overflow:hidden}
.row:hover .row-title{text-decoration:underline; text-decoration-thickness:1px; text-underline-offset:3px}
.row-meta{margin-top:7px; font-size:11.5px; color:var(--ink-3); display:flex; gap:6px; align-items:center; font-variant-numeric:tabular-nums; flex-wrap:wrap}
.meta-chip{font-size:11.5px; font-weight:550; color:var(--ink-2)}
.badge{color:var(--breaking); font-weight:750; font-size:10.5px; letter-spacing:.06em}

/* 알림 */
.toast{position:fixed; bottom:28px; left:50%; transform:translateX(-50%) translateY(120px);
  background:var(--ink); color:var(--ground); font-size:13px; font-weight:600; padding:11px 20px; border-radius:12px;
  box-shadow:0 18px 40px -12px rgba(0,0,0,.45); z-index:100; transition:transform .3s cubic-bezier(.2,.8,.2,1); pointer-events:none}
.toast.show{transform:translateX(-50%) translateY(0)}

footer{margin-top:64px; padding-top:20px; border-top:3px double var(--rule); display:flex; gap:16px; flex-wrap:wrap; align-items:baseline;
  justify-content:space-between; font-size:12px; color:var(--ink-3)}
.foot-brand{font-family:"Noto Serif KR",Georgia,serif; font-size:17px; font-weight:800; color:var(--ink); letter-spacing:-.03em}
.foot-meta{display:flex; gap:8px; flex-wrap:wrap; align-items:center; font-variant-numeric:tabular-nums}
#countdown{color:var(--ink); font-weight:600}

/* 첫 등장 */
@media (prefers-reduced-motion: no-preference){
  .masthead,.topic-nav,.brief,.editorial-grid{animation:rise .6s cubic-bezier(.2,.8,.2,1) both}
  .topic-nav{animation-delay:.05s} .brief{animation-delay:.1s} .editorial-grid{animation-delay:.16s}
  @keyframes rise{from{opacity:0; transform:translateY(8px)} to{opacity:1; transform:none}}
}

/* ---------- 휴대폰 ---------- */
@media (max-width:768px){
  html{scroll-padding-top:96px}
  .top-main{padding:0 16px; height:50px}
  .brand-live{display:none}
  .stamp-sfx{display:none}
  .stamp{margin-right:0}
  .icon-btn{width:34px; height:34px}
  .metals-in{padding:0 16px; height:34px}
  .metal{padding:0 12px; font-size:12px}
  .search-kbd{display:none}

  main{padding:0 16px calc(72px + env(safe-area-inset-bottom))}
  .masthead{padding:20px 0 20px}
  .dateline{margin-bottom:16px; padding-bottom:12px; font-size:11.5px}
  .dl-right{display:none}
  .masthead-in{gap:18px}
  .masthead-lead{flex-basis:100%}
  .wordmark{font-size:clamp(34px, 10.5vw, 46px)}
  .wordmark-sub{font-size:12.5px; margin-top:10px}
  .masthead-meta{display:grid; grid-template-columns:1fr 1fr; width:100%; gap:8px}
  .svc{min-width:0; padding:10px 10px; gap:9px; border-radius:12px}
  .svc-ico{width:30px; height:30px; border-radius:8px}
  .svc-ico svg{width:16px; height:16px}
  .svc-arrow{display:none}
  .fb-title,.ab-title{font-size:12.5px}
  .fb-sub{font-size:11px}

  .topic-nav{gap:20px; margin:0 -16px 26px; padding:0 16px;
    -webkit-mask-image:linear-gradient(90deg, transparent 0, #000 16px, #000 calc(100% - 28px), transparent 100%);
            mask-image:linear-gradient(90deg, transparent 0, #000 16px, #000 calc(100% - 28px), transparent 100%)}
  .m-btn{font-size:14px; padding:13px 0 11px}

  .brief{margin-bottom:36px}
  .brief .sec-note{display:none}
  .toast{white-space:nowrap}
  .brief-grid{grid-template-columns:1fr; grid-template-rows:none; border-radius:16px}
  .brief-item:not(:first-child){grid-column:1}
  .brief-item:first-child{grid-row:auto; border-right:0; padding:22px 20px 20px; gap:14px}
  .brief-item:first-child .brief-num{font-size:40px}
  .brief-item:first-child .brief-title{font-size:21px}
  .brief-item:nth-child(n+2){border-top:1px solid var(--hairline-2)}
  .brief-item{padding:14px 18px; gap:12px}
  .brief-title{font-size:14.5px}

  .card{border-radius:16px}
  .f-row{display:flex; flex-wrap:wrap; align-items:center; gap:6px 8px; padding:14px 18px}
  .f-title{order:1; flex-basis:100%; white-space:normal; font-size:15px; font-weight:600; line-height:1.5;
    display:-webkit-box; -webkit-line-clamp:2; -webkit-box-orient:vertical}
  .f-meta-wrap{order:2; gap:8px}
  .f-row .f-time{order:3}
  .f-row .f-time::before{content:"·"; margin-right:8px; opacity:.5}
  .b-item{padding:14px 18px}
  .b-list li:first-child .b-item{padding:18px 18px 16px}
  .stock-link{padding:10px 18px}

  .detail-head{padding:20px 18px 16px; gap:10px 14px}
  .detail-name{font-size:25px; flex-basis:100%}
  .pin-toggle{margin-left:auto}
  .d-list{grid-template-columns:1fr}
  .group{padding:18px 18px 6px}
  .row{padding:10px 18px 14px}
  footer{flex-direction:column; gap:8px}
}

/* ---------- 띠별 운세 ---------- */
.fortune-hero{padding:28px 28px 20px; border-bottom:1px solid var(--hairline);
  background:linear-gradient(180deg, color-mix(in srgb, var(--violet) 7%, var(--surface)) 0%, var(--surface) 100%)}
.fortune-hero-in{display:flex; justify-content:space-between; align-items:flex-end; gap:16px; flex-wrap:wrap; margin-bottom:20px}
.fortune-title-wrap{flex:1; min-width:260px}
.fortune-pill{display:inline-flex; align-items:center; gap:6px; font-size:11.5px; font-weight:650; color:var(--violet);
  background:color-mix(in srgb, var(--violet) 12%, transparent); padding:3px 10px; border-radius:980px; margin-bottom:10px}
.fortune-main-title{font-size:30px; font-weight:800; margin:0 0 6px; letter-spacing:-.04em}
.fortune-sub{font-size:13px; color:var(--ink-2); margin:0}
.my-zodiac-banner{display:inline-flex; align-items:center; gap:8px; background:var(--surface); border:1px solid var(--hairline);
  padding:7px 14px; border-radius:12px}
.my-z-tag{font-size:11.5px; font-weight:700; color:var(--gold)}
.my-z-text{font-size:12.5px; font-weight:600; color:var(--ink)}
.my-z-jump{font-size:12.5px; font-weight:700; color:var(--ink); cursor:pointer; padding:2px 6px; text-decoration:underline; text-underline-offset:3px}
.z-chips-scroll{overflow-x:auto; scrollbar-width:none; margin:0 -28px; padding:0 28px}
.z-chips-scroll::-webkit-scrollbar{display:none}
.z-chips-in{display:flex; gap:6px; width:max-content}
.z-chip-btn{font-size:12.5px; font-weight:600; color:var(--ink-2); background:var(--surface); border:1px solid var(--hairline);
  padding:6px 12px; border-radius:980px; cursor:pointer; transition:all .15s ease; white-space:nowrap}
.z-chip-btn:hover{color:var(--ink); border-color:var(--ink-3)}
.z-chip-btn.active{background:var(--ink); color:var(--ground); border-color:var(--ink)}
.zodiacs-grid{display:grid; grid-template-columns:repeat(auto-fit, minmax(330px, 1fr)); gap:18px; padding:24px 28px 28px}
.z-card{background:var(--surface); border:1px solid var(--hairline); border-radius:16px; overflow:hidden; display:flex; flex-direction:column;
  transition:border-color .2s ease, box-shadow .2s ease}
.z-card:hover{border-color:var(--ink-3); box-shadow:var(--shadow-hover)}
.z-card.is-my-zodiac{border-color:var(--gold); box-shadow:0 0 0 1px var(--gold)}
.z-card-head{padding:16px 20px; border-bottom:1px solid var(--hairline-2); display:flex; justify-content:space-between; align-items:center; gap:12px}
.z-badge-wrap{display:flex; align-items:center; gap:12px; min-width:0; flex:1}
.z-emoji{font-size:30px; line-height:1; flex:none}
.z-name-block{display:flex; flex-direction:column; gap:2px; min-width:0; flex:1}
.z-name{font-size:17px; font-weight:750; margin:0; letter-spacing:-.025em}
.z-hanja{font-size:12.5px; font-weight:500; color:var(--ink-3)}
.z-keyword{font-size:12px; color:var(--ink-2)}
.z-keyword b{color:var(--ink); font-weight:650}
.z-score-block{text-align:right; flex:none}
.z-score-label{font-size:11px; color:var(--ink-3); font-weight:600; display:block}
.z-score-val{font-size:14px; font-variant-numeric:tabular-nums; display:flex; align-items:center; gap:4px}
.z-stars{color:var(--gold); font-size:12px; letter-spacing:-1px}
.z-score-val b{font-size:15px; color:var(--ink); font-weight:750}
.z-body{padding:18px 20px; display:flex; flex-direction:column; gap:16px; flex:1}
.z-section{display:flex; flex-direction:column; gap:6px}
.z-sec-title{font-size:12px; font-weight:700; color:var(--ink-3)}
.z-desc{font-size:14px; line-height:1.65; color:var(--ink); margin:0}
.z-advice{font-weight:550; background:var(--tint); padding:11px 13px; border-radius:10px; border-left:2px solid var(--gold)}
.z-years-grid{display:flex; flex-direction:column; gap:6px; padding:2px 0}
.z-year-row{display:flex; align-items:baseline; gap:10px; font-size:12.5px; line-height:1.5}
.z-yr{font-weight:700; color:var(--ink); white-space:nowrap; flex:none; font-variant-numeric:tabular-nums}
.z-yr-tip{color:var(--ink-2); flex:1}
.z-lucky-bar{display:flex; align-items:center; gap:6px; flex-wrap:wrap; font-size:12px; color:var(--ink-2);
  padding:10px 12px; background:var(--tint); border-radius:10px; margin-top:auto}
.z-lucky-item b{color:var(--ink); font-weight:650}
.z-lucky-sep{opacity:.4}
.z-card-foot{display:flex; align-items:center; gap:8px}
.z-copy-btn,.z-pin-btn{flex:1; font-size:12.5px; font-weight:600; padding:9px 10px; border-radius:10px; cursor:pointer;
  transition:all .15s ease; text-align:center; border:1px solid var(--hairline)}
.z-copy-btn:hover,.z-pin-btn:hover{border-color:var(--ink-3)}
.z-pin-btn.active{background:var(--ink); color:var(--ground); border-color:var(--ink)}
@media (max-width:768px){
  .fortune-hero{padding:20px 18px 16px}
  .fortune-hero-in{flex-direction:column; align-items:flex-start; gap:12px; margin-bottom:14px}
  .fortune-title-wrap{min-width:0; width:100%}
  .fortune-main-title{font-size:23px; line-height:1.3}
  .fortune-sub{font-size:12px}
  .my-zodiac-banner{width:100%; justify-content:space-between; padding:8px 12px}
  .z-chips-scroll{margin:0 -18px; padding:0 18px}
  .zodiacs-grid{grid-template-columns:1fr; padding:14px 14px 18px; gap:12px}
  .z-card-head{align-items:flex-start; padding:14px 14px; gap:10px}
  .z-emoji{font-size:26px}
  .z-name{font-size:16px}
  .z-keyword{font-size:11.5px}
  .z-body{padding:14px; gap:14px}
  .z-desc{font-size:13.5px}
  .z-year-row{flex-direction:column; gap:2px; padding:4px 0}
  .z-year-row + .z-year-row{border-top:1px dashed var(--hairline)}
  .z-lucky-bar{flex-direction:column; align-items:flex-start; gap:4px}
  .z-lucky-sep{display:none}
}
</style>
</head>
<body>

<div class="top">
  <div class="top-main">
    <div class="top-left">
      <a class="brand" href="/" id="brand-refresh" title="세상돌아가는 판세 (새로고침)">
        <span class="brand-mark" aria-hidden="true"><svg viewBox="0 0 16 16"><path d="M2.5 11.5l3.5-4 3 2.5 4.5-6"/></svg></span>
        <span class="brand-badge">PANSE</span>
      </a>
      <span class="brand-live"><span class="dot-live"></span>LIVE</span>
      <span class="nav-new" id="navnew"></span>
    </div>
    <div class="top-right">
      <span class="stamp" id="stamp" title="마지막 갱신 시각"><span class="stamp-time">$UPDATED_HM</span><span class="stamp-sfx">갱신</span><span class="stamp-late" id="stamp-late"></span></span>
      <button class="icon-btn" id="search-open" type="button" aria-label="기사 검색 (⌘K)" title="기사 검색 (⌘K)"><svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg></button>
      <button class="icon-btn" id="theme-toggle" type="button" aria-label="테마 전환"><svg viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg></button>
    </div>
  </div>
  <div class="metals-ribbon">
    <div class="metals-in">
$METALS
    </div>
  </div>
</div>

<main>
  <header class="masthead">
    <div class="dateline">
      <span class="masthead-date"><b>$DATE_LONG</b></span><span class="dl-dot"></span>
      <span class="masthead-stat">$TOPIC_COUNT · 핵심 뉴스 <b>$TOTAL건</b></span>
      <span class="dl-right">30분마다 자동 갱신</span>
    </div>
    <div class="masthead-in">
      <div class="masthead-lead">
        <h1 class="wordmark"><a href="/" id="wordmark-refresh" title="세상돌아가는 판세 (새로고침)">세상돌아가는 판세</a></h1>
        <p class="wordmark-sub">$SUBTITLE</p>
      </div>
      <div class="masthead-meta">
        <button class="svc fortune-banner-btn" type="button" id="fortune-banner-btn" title="오늘의 12간지 띠별 재물·투자 운세 보기">
          <span class="svc-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 3l1.9 5.6L19.5 10l-5.6 1.9L12 17.5l-1.9-5.6L4.5 10l5.6-1.4z"/><path d="M18.5 16.5l.7 1.8 1.8.7-1.8.7-.7 1.8-.7-1.8-1.8-.7 1.8-.7z"/></svg></span>
          <span class="fb-text">
            <span class="fb-title">오늘의 띠별 재물운</span>
            <span class="fb-sub">나의 투자 처세술 보기</span>
          </span>
          <svg class="i svc-arrow" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg>
        </button>
        <a class="svc apt-banner-btn" href="/apt/" title="아파트 청약 일정·분양가·자격 보기">
          <span class="svc-ico" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 20V10l8-6 8 6v10"/><path d="M9.5 20v-5.5h5V20"/><path d="M3 20h18"/></svg></span>
          <span class="fb-text">
            <span class="ab-title">아파트 청약 캘린더</span>
            <span class="fb-sub">$APT_SUB</span>
          </span>
          <svg class="i svc-arrow" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></svg>
        </a>
      </div>
    </div>
  </header>

  <nav class="topic-nav" id="tabmenu" role="tablist" aria-label="주제 메뉴">
    <button class="m-btn" type="button" role="tab" data-view="all" aria-selected="true">전체</button>
$MENU
  </nav>

  <!-- 검색은 접어두고 상단 돋보기 버튼(⌘K)으로 연다 -->
  <div class="search-bar hidden" id="search-bar">
    <div class="search-in">
      <svg class="search-icon i" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M20 20l-4.2-4.2"/></svg>
      <input id="search-input" class="search-input" type="search" placeholder="키워드로 기사 찾기 (예: 금리, 엔비디아, 아파트, HBM)" autocomplete="off">
      <span class="search-kbd" title="검색 단축키">⌘K</span>
      <button id="search-clear" class="search-clear hidden" type="button" aria-label="검색어 지우기">✕</button>
    </div>
  </div>

  <div id="search-section" class="card hidden">
    <div class="card-head">
      <span class="eyebrow" id="search-count">검색 결과 0건</span>
    </div>
    <ul class="feed" id="search-list"></ul>
  </div>

  <div id="overview">
    <section class="brief" aria-label="오늘의 판세 브리핑">
      <div class="sec-head">
        <h2 class="sec-title">오늘의 판세</h2>
        <span class="sec-note">갈래마다 가장 최근의 핵심 기사 한 줄씩</span>
        <button class="brief-copy" id="copy-briefing" type="button"><svg class="i" viewBox="0 0 24 24"><rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>브리핑 복사</button>
      </div>
      <div class="brief-grid" id="briefing-container">
$BRIEFING
      </div>
    </section>

    <div class="editorial-grid">
      <div class="grid-main">
        <section aria-labelledby="z3" class="section-block">
          <div class="zone-head">
            <h2 class="zone-title" id="z3">실시간 흐름</h2>
            <span class="zone-note">$TOPIC_COUNT를 최신순으로</span>
          </div>
          <div class="card">
            <ul class="feed">
$FEED
            </ul>
            <button class="more" id="more" type="button">나머지 $REST건 더보기</button>
          </div>
        </section>
      </div>

      <div class="grid-side">
        <section aria-labelledby="z2" class="section-block">
          <div class="zone-head$BREAKING_CLS">
            <h2 class="zone-title" id="z2">$BREAKING_LABEL</h2>
            <span class="zone-note">$BREAKING_NOTE</span>
          </div>
          <div class="card">
            <ul class="b-list">
$BREAKING
            </ul>
          </div>
        </section>
        <section aria-labelledby="z-stocks" class="section-block">
          <div class="zone-head">
            <h2 class="zone-title" id="z-stocks">인기 종목</h2>
            <span class="zone-note">증시 검색 상위 10</span>
          </div>
          <div class="card stocks-card">
            <div class="stocks-tabs">
              <button class="s-tab-btn active" type="button" data-stock-view="domestic">국내</button>
              <button class="s-tab-btn" type="button" data-stock-view="overseas">해외 빅테크</button>
            </div>
            <ul class="stocks-list" id="stocks-domestic">
$STOCKS_DOMESTIC
            </ul>
            <ul class="stocks-list hidden" id="stocks-overseas">
$STOCKS_OVERSEAS
            </ul>
          </div>
        </section>
      </div>
    </div>
  </div>

$DETAILS

  <!--SITE_CONTACT-->

  <footer>
    <span class="foot-brand">세상돌아가는 판세</span>
    <span class="foot-meta">
      <span>구글 뉴스 RSS · 최근 3일</span><span class="sep">·</span>
      <span>유사·홍보성 기사 자동 필터링</span><span class="sep">·</span>
      <span>다음 갱신 <span id="countdown">–</span></span>
    </span>
  </footer>
</main>

<div class="toast" id="toast">알림</div>

<script>
(function(){
  var GEN = $GEN_TS * 1000;
  var PERIOD = 30 * 60 * 1000;        // 갱신 주기(30분)에 맞춘 카운트다운
  var MIN_GAP = 5 * 60 * 1000;        // 재확인 최소 간격
  var MAX_GAP = 60 * 60 * 1000;

  /* 갱신이 늦어지면 리로드해도 같은 페이지가 온다. 그대로 두면 3초마다
     무한 리로드가 되므로, 내용이 안 바뀐 횟수만큼 확인 간격을 늘린다. */
  var misses = 0;
  try {
    var seen = Number(sessionStorage.getItem("panse-gen") || 0);
    if (seen && seen === GEN) {
      misses = Math.min(Number(sessionStorage.getItem("panse-miss") || 0) + 1, 4);
    } else {
      sessionStorage.setItem("panse-gen", String(GEN));
    }
    sessionStorage.setItem("panse-miss", String(misses));
  } catch (e) {}

  var backoff = Math.min(MIN_GAP * Math.pow(2, misses), MAX_GAP);
  var DEADLINE = Math.max(
    GEN + PERIOD + Math.floor(Math.random() * 120000),
    Date.now() + backoff
  );
  var NAMES = $NAMES;
  NAMES["bookmarks"] = "스크랩";
  NAMES["fortune"] = "운세";

  function showToast(msg){
    var t = document.getElementById("toast");
    t.textContent = msg;
    t.classList.add("show");
    setTimeout(function(){ t.classList.remove("show"); }, 2000);
  }

  function rel(ts){
    var m = Math.floor((Date.now() - ts * 1000) / 60000);
    if (m < 1) return "방금";
    if (m < 60) return m + "분 전";
    var h = Math.floor(m / 60);
    if (h < 24) return h + "시간 전";
    return Math.floor(h / 24) + "일 전";
  }
  function paintTimes(){
    /* 북마크 버튼도 data-ts를 메타데이터로 갖고 있어 제외해야 한다
       (제외하지 않으면 🔖 라벨이 "4분 전"으로 덮어써진다) */
    document.querySelectorAll("[data-ts]:not(.bm-btn)").forEach(function(el){
      el.textContent = rel(Number(el.getAttribute("data-ts")));
    });
  }
  paintTimes(); setInterval(paintTimes, 60000);

  /* 지난번에 본 이후 들어온 기사 카운트 */
  try {
    var seen = Number(localStorage.getItem("news-seen") || 0), n = 0;
    if (seen) {
      document.querySelectorAll(".f-item [data-ts]").forEach(function(el){
        if (Number(el.getAttribute("data-ts")) > seen) n++;
      });
      if (n > 0) {
        var nb = document.getElementById("navnew");
        nb.textContent = "지난번 이후 " + n + "건";
        nb.classList.add("show");
      }
    }
    localStorage.setItem("news-seen", String(Math.floor(Date.now() / 1000)));
  } catch (e) {}

  /* 다음 갱신 카운트다운 & 스마트 리로드 */
  /* 갱신이 2시간 넘게 멈추면 시각 표시를 경고색으로 바꾼다 */
  var stampEl = document.getElementById("stamp");
  var stampLate = document.getElementById("stamp-late");
  function paintStale(){
    if (!stampEl) return;
    var hrs = (Date.now() - GEN) / 3600000;
    var late = hrs >= 2;
    stampEl.classList.toggle("is-late", late);
    // 갱신이 멈췄는데 초록 LIVE 배지가 켜져 있으면 모순이다
    var liveEl = document.querySelector(".brand-live");
    if (liveEl) liveEl.classList.toggle("is-late", late);
    if (stampLate) {
      stampLate.textContent = late
        ? (hrs >= 24 ? " · " + Math.floor(hrs / 24) + "일째 갱신 없음" : " · " + Math.floor(hrs) + "시간째 갱신 없음")
        : "";
    }
    if (late) stampEl.title = "자동 갱신이 멈춘 것 같습니다. 눌러서 새로고침하세요.";
  }
  paintStale(); setInterval(paintStale, 60000);
  if (stampEl) stampEl.addEventListener("click", function(){ doReload(); });

  var cd = document.getElementById("countdown");
  var reloading = false;
  function doReload(){
    if (reloading) return;
    reloading = true;
    var url = new URL(window.location.href);
    url.searchParams.set("t", String(Date.now()));
    window.location.replace(url.toString());
  }
  function tick(){
    var left = DEADLINE - Date.now();
    if (left <= 0){
      cd.textContent = "새 소식 확인 중...";
      if (document.hidden) return;   // 보고 있지 않은 탭은 건드리지 않는다
      if (!window._reloadScheduled) {
        window._reloadScheduled = true;
        DEADLINE = Date.now() + backoff;   // 다음 확인을 미리 미뤄 연쇄 리로드를 막는다
        setTimeout(doReload, 3000);
      }
      return;
    }
    var m = Math.floor(left / 60000), s = Math.floor(left % 60000 / 1000);
    cd.textContent = m + "분 " + (s < 10 ? "0" : "") + s + "초";
  }
  tick(); setInterval(tick, 1000);

  var brandEl = document.getElementById("brand-refresh");
  var wordmarkEl = document.getElementById("wordmark-refresh");
  if (brandEl) brandEl.addEventListener("click", function(e){ e.preventDefault(); doReload(); });
  if (wordmarkEl) wordmarkEl.addEventListener("click", function(e){ e.preventDefault(); doReload(); });

  /* 전체 흐름 더보기 */
  var LIMIT = 18, expanded = false;
  var feedRows = [].slice.call(document.querySelectorAll(".f-item"));
  var more = document.getElementById("more");
  function paintFeed(){
    feedRows.forEach(function(r, i){ r.classList.toggle("hidden", !expanded && i >= LIMIT); });
    if (more) more.classList.toggle("hidden", expanded || feedRows.length <= LIMIT);
  }
  if (more) more.addEventListener("click", function(){ expanded = true; paintFeed(); });
  paintFeed();

  /* 핀(Pin) 즐겨찾기 상태 관리 */
  var PINS_KEY = "panse-pins";
  function getPins(){
    try { return JSON.parse(localStorage.getItem(PINS_KEY) || "[]"); } catch(e){ return []; }
  }
  function setPins(pins){
    try { localStorage.setItem(PINS_KEY, JSON.stringify(pins)); } catch(e){}
  }
  function syncPinsUI(){
    var pins = getPins();
    document.querySelectorAll(".pin-toggle").forEach(function(btn){
      var topic = btn.dataset.topic;
      var isPinned = pins.indexOf(topic) >= 0;
      btn.classList.toggle("pinned", isPinned);
      btn.textContent = isPinned ? "★ 핀 고정됨" : "☆ 핀 고정";
    });
  }
  document.querySelectorAll(".pin-toggle").forEach(function(btn){
    btn.addEventListener("click", function(){
      var topic = btn.dataset.topic;
      var pins = getPins();
      var idx = pins.indexOf(topic);
      if (idx >= 0) pins.splice(idx, 1);
      else pins.push(topic);
      setPins(pins);
      syncPinsUI();
      showToast(idx >= 0 ? "핀 고정이 해제되었습니다." : "📌 상단 고정되었습니다.");
    });
  });
  syncPinsUI();

  /* ☀️/🌙 테마 토글 버튼 관리 */
  var themeBtn = document.getElementById("theme-toggle");
  function getPreferredTheme(){
    var saved = localStorage.getItem("panse-theme");
    if (saved) return saved;
    return window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
  }
  function updateThemeUI(theme){
    document.documentElement.setAttribute("data-theme", theme);
    try { localStorage.setItem("panse-theme", theme); } catch(e){}
    if (themeBtn) {
      themeBtn.innerHTML = theme === "dark"
        ? '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6l1.4 1.4M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4L6 18M18 6l1.4-1.4"/></svg>'
        : '<svg viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>';
      themeBtn.title = theme === "dark" ? "라이트 모드로 전환" : "다크 모드로 전환";
    }
  }
  updateThemeUI(getPreferredTheme());
  if (themeBtn) {
    themeBtn.addEventListener("click", function(){
      var current = document.documentElement.getAttribute("data-theme") || getPreferredTheme();
      var next = current === "dark" ? "light" : "dark";
      updateThemeUI(next);
      showToast(next === "dark" ? "🌙 다크 모드로 전환되었습니다." : "☀️ 라이트 모드로 전환되었습니다.");
    });
  }

  /* 🔖 북마크(스크랩) 시스템 */
  var BM_KEY = "panse-bookmarks";
  function getBookmarks(){
    try { return JSON.parse(localStorage.getItem(BM_KEY) || "[]"); } catch(e){ return []; }
  }
  function setBookmarks(bms){
    try { localStorage.setItem(BM_KEY, JSON.stringify(bms)); } catch(e){}
  }
  function updateBookmarkButtons(){
    var bms = getBookmarks();
    var links = bms.map(function(b){ return b.link; });
    document.querySelectorAll(".bm-btn").forEach(function(btn){
      btn.classList.toggle("active", links.indexOf(btn.dataset.link) >= 0);
    });
    var badge = document.getElementById("bm-badge");
    if (badge) badge.textContent = bms.length;
    var totalEl = document.getElementById("bm-total");
    if (totalEl) totalEl.textContent = bms.length;
  }
  function renderBookmarks(){
    var bms = getBookmarks();
    var list = document.getElementById("bm-list");
    if (!list) return;
    if (bms.length === 0){
      list.innerHTML = '<li style="padding:40px 20px; text-align:center; color:var(--ink-3); font-size:14.5px;">아직 스크랩한 기사가 없습니다.<br><span style="font-size:12px; opacity:0.75; margin-top:4px; display:inline-block;">기사 우측의 🔖 버튼을 눌러 관심 기사를 모아보세요.</span></li>';
      return;
    }
    list.innerHTML = bms.map(function(it){
      return '<li class="f-item" data-topic="' + it.topicId + '">' +
        '<div class="f-row t-' + it.topicId + '">' +
        '<a class="f-title" href="' + it.link + '" target="_blank" rel="noopener">' + it.title + '</a>' +
        '<div class="f-meta-wrap">' +
        '<span class="f-tag"><span class="swatch"></span>' + (it.topicName || "뉴스") + '</span>' +
        '<span class="f-src">' + it.src + '</span><span class="sep">·</span>' +
        '<span class="f-time" data-ts="' + it.ts + '">' + rel(it.ts) + '</span>' +
        '</div>' +
        '<button class="bm-btn active" data-link="' + it.link + '" data-title="' + it.title.replace(/"/g, '&quot;') + '" data-src="' + it.src + '" data-ts="' + it.ts + '" data-topic="' + it.topicId + '" data-topicname="' + it.topicName + '" type="button" aria-label="북마크 해제">🔖</button>' +
        '</div></li>';
    }).join("");
    list.querySelectorAll(".bm-btn").forEach(function(btn){
      btn.addEventListener("click", function(e){
        e.preventDefault(); e.stopPropagation();
        toggleBookmark({
          link: btn.dataset.link, title: btn.dataset.title, src: btn.dataset.src,
          ts: Number(btn.dataset.ts), topicId: btn.dataset.topic, topicName: btn.dataset.topicname
        });
      });
    });
  }
  function toggleBookmark(article){
    var bms = getBookmarks();
    var idx = bms.findIndex(function(b){ return b.link === article.link; });
    if (idx >= 0) {
      bms.splice(idx, 1);
      showToast("🔖 스크랩이 해제되었습니다.");
    } else {
      bms.unshift(article);
      showToast("✓ 기사가 스크랩되었습니다.");
    }
    setBookmarks(bms);
    updateBookmarkButtons();
    if (cur === "bookmarks") renderBookmarks();
  }

  document.querySelectorAll(".bm-btn").forEach(function(btn){
    btn.addEventListener("click", function(e){
      e.preventDefault(); e.stopPropagation();
      toggleBookmark({
        link: btn.dataset.link, title: btn.dataset.title, src: btn.dataset.src,
        ts: Number(btn.dataset.ts), topicId: btn.dataset.topic, topicName: btn.dataset.topicname
      });
    });
  });
  updateBookmarkButtons();

  /* 📋 오늘의 6줄 브리핑 복사 */
  var copyBtn = document.getElementById("copy-briefing");
  if (copyBtn) {
    copyBtn.addEventListener("click", function(){
      var items = [].slice.call(document.querySelectorAll(".brief-item"));
      var text = "[세상돌아가는 판세 - 오늘의 핵심 요약]\n";
      items.forEach(function(it, idx){
        var tag = it.querySelector(".brief-tag").textContent.trim();
        var title = it.querySelector(".brief-title").textContent.trim();
        text += (idx + 1) + ". [" + tag + "] " + title + "\n";
      });
      text += "\n🔗 https://daseot-news.surge.sh";
      navigator.clipboard.writeText(text).then(function(){
        showToast("✓ 오늘의 6줄 브리핑이 복사되었습니다!");
      }).catch(function(){
        showToast("복사에 실패했습니다.");
      });
    });
  }

  /* 🔍 실시간 기사 빠른 검색 */
  var searchInput = document.getElementById("search-input");
  var searchClear = document.getElementById("search-clear");
  var searchSection = document.getElementById("search-section");
  var searchList = document.getElementById("search-list");
  var searchCount = document.getElementById("search-count");

  var allArticles = [];
  document.querySelectorAll(".feed .f-item, .d-list .d-item").forEach(function(el){
    var a = el.querySelector("a");
    if (!a) return;
    var titleEl = el.querySelector(".f-title, .row-title");
    var srcEl = el.querySelector(".f-src, .meta-chip");
    var timeEl = el.querySelector("[data-ts]");
    var topic = el.dataset.topic || el.closest("section")?.dataset.topic || "";
    if (titleEl && a.href && !allArticles.some(function(x){ return x.link === a.href; })) {
      allArticles.push({
        title: titleEl.textContent.trim(),
        link: a.href,
        src: srcEl ? srcEl.textContent.trim() : "",
        ts: timeEl ? Number(timeEl.dataset.ts) : 0,
        topic: topic,
        topicName: NAMES[topic] || "뉴스"
      });
    }
  });

  function doSearch(kw){
    kw = (kw || "").trim().toLowerCase();
    if (searchClear) searchClear.classList.toggle("hidden", !kw);
    if (!kw) {
      if (searchSection) searchSection.classList.add("hidden");
      return;
    }
    var matches = allArticles.filter(function(it){
      return it.title.toLowerCase().indexOf(kw) >= 0 ||
             it.src.toLowerCase().indexOf(kw) >= 0 ||
             it.topicName.toLowerCase().indexOf(kw) >= 0;
    });
    if (searchCount) searchCount.textContent = "검색 결과 " + matches.length + "건";
    if (searchSection) searchSection.classList.remove("hidden");
    if (!searchList) return;
    if (matches.length === 0) {
      searchList.innerHTML = '<li style="padding:30px; text-align:center; color:var(--ink-3); font-size:14px;">검색 결과가 없습니다.</li>';
      return;
    }
    searchList.innerHTML = matches.map(function(it){
      return '<li class="f-item" data-topic="' + it.topic + '">' +
        '<div class="f-row t-' + it.topic + '">' +
        '<span class="f-time" data-ts="' + it.ts + '">' + rel(it.ts) + '</span>' +
        '<a class="f-title" href="' + it.link + '" target="_blank" rel="noopener">' + it.title + '</a>' +
        '<div class="f-meta-wrap">' +
        '<span class="f-tag"><span class="swatch"></span>' + it.topicName + '</span>' +
        '<span class="f-src">' + it.src + '</span>' +
        '</div>' +
        '</div></li>';
    }).join("");
  }

  if (searchInput) {
    searchInput.addEventListener("input", function(){ doSearch(searchInput.value); });
    searchInput.addEventListener("keydown", function(e){
      if (e.key === "Escape") {
        searchInput.value = "";
        doSearch("");
      }
    });
  }
  if (searchClear) {
    searchClear.addEventListener("click", function(){
      searchInput.value = "";
      doSearch("");
      searchInput.focus();
    });
  }

  /* 검색창은 접어둔 상태가 기본. 돋보기 버튼이나 ⌘K로 펼친다. */
  var searchBar = document.getElementById("search-bar");
  function openSearch(){
    if (searchBar) searchBar.classList.remove("hidden");
    if (searchInput) { searchInput.focus(); searchInput.select(); }
  }
  var searchOpen = document.getElementById("search-open");
  if (searchOpen) searchOpen.addEventListener("click", openSearch);
  window.addEventListener("keydown", function(e){
    if ((e.metaKey || e.ctrlKey) && e.key === "k") { e.preventDefault(); openSearch(); }
    if (e.key === "Escape" && searchBar && !searchBar.classList.contains("hidden")) {
      if (searchInput) { searchInput.value = ""; searchInput.dispatchEvent(new Event("input")); }
      searchBar.classList.add("hidden");
    }
  });

  /* 화면 뷰 전환 */
  var overview = document.getElementById("overview");
  var details = [].slice.call(document.querySelectorAll(".detail"));
  var menu = [].slice.call(document.querySelectorAll(".m-btn[data-view]"));

  function show(view){
    if (view === "all"){
      if (overview) overview.classList.remove("hidden");
      details.forEach(function(d){ d.classList.add("hidden"); });
    } else if (view === "bookmarks") {
      if (overview) overview.classList.add("hidden");
      details.forEach(function(d){
        d.classList.toggle("hidden", d.dataset.topic !== "bookmarks");
      });
      renderBookmarks();
    } else if (view === "fortune") {
      if (overview) overview.classList.add("hidden");
      details.forEach(function(d){
        d.classList.toggle("hidden", d.dataset.topic !== "fortune");
      });
      syncMyZodiacUI();
    } else {
      if (overview) overview.classList.add("hidden");
      details.forEach(function(d){
        d.classList.toggle("hidden", d.dataset.topic !== view);
      });
    }
    menu.forEach(function(b){
      var match = b.dataset.view === view;
      b.setAttribute("aria-selected", match ? "true" : "false");
    });
  }

  var cur = "all";
  try {
    var savedView = localStorage.getItem("news-view");
    if (savedView && (savedView === "all" || savedView === "bookmarks" || NAMES[savedView])) {
      cur = savedView;
    }
  } catch (e) {}
  show(cur);

  function go(view){
    cur = view;
    try { localStorage.setItem("news-view", view); } catch (e) {}
    show(view);
    var soft = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    window.scrollTo({ top: 0, behavior: soft ? "auto" : "smooth" });
  }

  /* 🔮 12간지 띠별 운세 인터랙션 */
  var MY_ZODIAC_KEY = "panse-my-zodiac";
  function getMyZodiac(){
    try { return localStorage.getItem(MY_ZODIAC_KEY) || ""; } catch(e){ return ""; }
  }
  function setMyZodiac(zId){
    try { localStorage.setItem(MY_ZODIAC_KEY, zId); } catch(e){}
  }
  function syncMyZodiacUI(){
    var myZ = getMyZodiac();
    var banner = document.getElementById("my-zodiac-banner");
    var textEl = document.getElementById("my-z-text");
    var jumpBtn = document.getElementById("my-z-jump");
    
    document.querySelectorAll(".z-card").forEach(function(card){
      var isMine = card.dataset.zodiac === myZ;
      card.classList.toggle("is-my-zodiac", isMine);
      var pinBtn = card.querySelector(".z-pin-btn");
      if (pinBtn) {
        pinBtn.classList.toggle("active", isMine);
        pinBtn.textContent = isMine ? "⭐ 내 띠로 설정됨" : "⭐ 내 띠로 설정";
      }
    });

    if (myZ && banner && textEl) {
      var targetCard = document.getElementById("zodiac-" + myZ);
      var zName = targetCard ? targetCard.querySelector(".z-name").textContent.split(" ")[0] : myZ;
      banner.style.display = "inline-flex";
      textEl.textContent = zName + " 운세가 등록되어 있습니다.";
      if (jumpBtn) {
        jumpBtn.onclick = function(){
          if (targetCard) {
            targetCard.scrollIntoView({ behavior: "smooth", block: "center" });
            targetCard.classList.add("is-my-zodiac");
          }
        };
      }
    } else if (banner) {
      banner.style.display = "none";
    }
  }

  document.querySelectorAll(".z-chip-btn").forEach(function(btn){
    btn.addEventListener("click", function(){
      var targetId = btn.dataset.target;
      var targetEl = document.getElementById(targetId);
      if (targetEl) {
        document.querySelectorAll(".z-chip-btn").forEach(function(b){ b.classList.toggle("active", b === btn); });
        targetEl.scrollIntoView({ behavior: "smooth", block: "center" });
        targetEl.style.transition = "box-shadow 0.3s ease";
        targetEl.style.boxShadow = "0 0 0 3px var(--blue), var(--shadow)";
        setTimeout(function(){ targetEl.style.boxShadow = ""; }, 1800);
      }
    });
  });

  document.querySelectorAll(".z-pin-btn").forEach(function(btn){
    btn.addEventListener("click", function(){
      var zId = btn.dataset.setMyZodiac;
      var zName = btn.dataset.name;
      var current = getMyZodiac();
      if (current === zId) {
        setMyZodiac("");
        showToast("내 띠 설정이 해제되었습니다.");
      } else {
        setMyZodiac(zId);
        showToast("⭐ " + zName + "가 내 띠로 저장되었습니다!");
      }
      syncMyZodiacUI();
    });
  });

  document.querySelectorAll(".z-copy-btn").forEach(function(btn){
    btn.addEventListener("click", function(){
      var zId = btn.dataset.copyZodiac;
      var zName = btn.dataset.name;
      var card = document.getElementById("zodiac-" + zId);
      if (!card) return;
      var title = "[세상돌아가는 판세 - 오늘의 " + zName + " 재물운]\n";
      var kw = card.querySelector(".z-keyword").textContent.trim();
      var score = card.querySelector(".z-score-val").textContent.trim();
      var overview = card.querySelector(".z-section:nth-of-type(1) .z-desc").textContent.trim();
      var advice = card.querySelector(".z-section:nth-of-type(2) .z-desc").textContent.trim();
      var lucky = card.querySelector(".z-lucky-bar").textContent.trim();
      
      var fullText = title + "🎯 " + kw + "\n💰 재물운: " + score + "\n\n📜 총평: " + overview + "\n💡 조언: " + advice + "\n✨ " + lucky + "\n\n🔗 https://daseot-news.surge.sh";
      navigator.clipboard.writeText(fullText).then(function(){
        showToast("✓ " + zName + " 오늘의 운세가 복사되었습니다!");
      }).catch(function(){
        showToast("복사에 실패했습니다.");
      });
    });
  });
  syncMyZodiacUI();

  var fortuneBannerBtn = document.getElementById("fortune-banner-btn");
  if (fortuneBannerBtn) {
    fortuneBannerBtn.addEventListener("click", function(e){
      e.preventDefault();
      go("fortune");
    });
  }


  /* 🔥 실시간 인기 종목 탭 전환 */
  document.querySelectorAll(".s-tab-btn").forEach(function(btn){
    btn.addEventListener("click", function(){
      var view = btn.dataset.stockView;
      document.querySelectorAll(".s-tab-btn").forEach(function(b){ b.classList.toggle("active", b === btn); });
      var domList = document.getElementById("stocks-domestic");
      var ovsList = document.getElementById("stocks-overseas");
      if (domList) domList.classList.toggle("hidden", view !== "domestic");
      if (ovsList) ovsList.classList.toggle("hidden", view !== "overseas");
    });
  });

  menu.forEach(function(b){ b.addEventListener("click", function(){ go(b.dataset.view); }); });
})();
</script>
</body>
</html>
""" )

LIGHT_VARS = """  --ground:#F5F3EE; --surface:#FFFFFF; --surface-solid:#FFFFFF; --surface-2:#EFECE6; --tint:rgba(20,22,26,.04);
  --hairline:rgba(20,22,26,.11); --hairline-2:rgba(20,22,26,.065); --rule:#14161A;
  --ink:#14161A; --ink-2:#535965; --ink-3:#8B909A;
  --blue:#2348C8; --gold:#B07D22; --breaking:#D7263D; --breaking-bg:rgba(215,38,61,.09);
  --violet:#6D4ACF; --teal:#0F7F86;
  --shadow:0 1px 2px rgba(20,22,26,.04); --shadow-hover:0 14px 30px -14px rgba(20,22,26,.22);
  --nav:rgba(245,243,238,.84); --live:#0E9F6E; --live-halo:rgba(14,159,110,.18);
  --up:#D7263D; --down:#2459D6;"""
DARK_VARS = """  --ground:#0C0D10; --surface:#141619; --surface-solid:#1A1D21; --surface-2:#1D2025; --tint:rgba(255,255,255,.045);
  --hairline:rgba(255,255,255,.10); --hairline-2:rgba(255,255,255,.06); --rule:#E8E9EB;
  --ink:#ECEDEF; --ink-2:#A6ABB3; --ink-3:#6F747D;
  --blue:#8AA6FF; --gold:#D9B36E; --breaking:#FF5D70; --breaking-bg:rgba(255,93,112,.13);
  --violet:#A98BFF; --teal:#4FC7CD;
  --shadow:none; --shadow-hover:0 18px 40px -18px rgba(0,0,0,.8);
  --nav:rgba(12,13,16,.8); --live:#34D399; --live-halo:rgba(52,211,153,.2);
  --up:#FF6B6B; --down:#6EA8FF;"""


def esc(s):
    return html.escape(str(s), quote=True)


TICKER = (
    (
        ("gold",   "금",      "$", "", 0, "금 현물 · 미국 달러/트로이온스"),
        ("silver", "은",      "$", "", 2, "은 현물 · 미국 달러/트로이온스"),
        ("oil",    "원유",    "$", "", 2, "WTI 원유 선물 · USD/배럴"),
        ("btc",    "비트코인", "$", "", 0, "비트코인 BTC/USD"),
    ),
    (
        ("bond",   "미국채10년", "", "%", 3, "미국 10년물 국채 금리"),
        ("usdkrw", "달러",    "₩", "", 1, "원/달러 · 하나은행 매매기준율"),
        ("jpykrw", "엔100",   "₩", "", 1, "원/100엔 · 하나은행 매매기준율"),
    ),
)


def market_html(m):
    if not m:
        return ""
    lines = []
    for group in TICKER:
        cells = []
        for key, label, prefix, suffix, digits, tip in group:
            val = m.get(key)
            if val is None:
                continue
            # 등락률이 어느 구간 기준인지 툴팁에 밝힌다 (소스마다 다르다)
            fx_t = m.get("fx_time")
            win = m.get("window_h")
            if key.endswith("krw") and fx_t:
                tip_str = f"{tip} ({fx_t} 고시 · 전일 대비)"
            elif key == "gold":
                tip_str = f"{tip} · 전일 종가 대비"
            elif key == "btc":
                tip_str = f"{tip} · 24시간 대비"
            elif key == "silver" and win:
                # 이력이 24시간을 채우기 전에는 실제 비교 구간을 그대로 적는다
                tip_str = f"{tip} · 최근 {min(win, 24)}시간 대비"
            else:
                tip_str = tip
            chg = m.get(f"{key}_chg")
            if chg is None:
                tag = ""
            elif chg > 0:
                tag = f'<span class="m-chg up">▲{chg:.2f}%</span>'
            elif chg < 0:
                tag = f'<span class="m-chg down">▼{abs(chg):.2f}%</span>'
            else:
                tag = '<span class="m-chg flat">0.00%</span>'
            cells.append(
                f'<span class="metal" title="{tip_str}"><span class="m-label">{label}</span><span class="m-value">{prefix}{val:,.{digits}f}{suffix}</span>{tag}</span>'
            )
        if cells:
            lines.append("        <span class=\"metal-row\">" + "".join(cells) + "</span>")
    rows = lines
    if not rows:
        return ""
    stale = ' title="시세를 새로 받지 못해 직전 값입니다"' if m.get("stale") else ""
    return f'    <div class="metals"{stale}>\n' + "\n".join(rows) + "\n    </div>"


WEEKDAYS = ["월", "화", "수", "목", "금", "토", "일"]


def date_long(now):
    return f"{now.year}년 {now.month}월 {now.day}일 {WEEKDAYS[now.weekday()]}요일"


def apt_summary(now):
    """청약 배너 부제: 접수 중·7일 내 접수 단지 수 (apt/apt.json 기준, 실패해도 기본 문구)."""
    try:
        sys.path.insert(0, str(HERE / "apt"))
        from render_apt import d, status
        cs = json.loads((HERE / "apt" / "apt.json").read_text(encoding="utf-8"))["complexes"]
        today = now.date()
        live = sum(status(c, today) == "접수중" for c in cs)
        soon = sum(1 for c in cs if status(c, today) == "접수예정" and (d(c["receipt"][0]) - today).days <= 7)
        if live or soon:
            return f"접수 중 <b>{live}</b> · 7일 내 {soon}곳 ›"
    except Exception:
        pass
    return "일정·분양가·자격 보기 ›"


def build():
    data = json.loads((HERE / "news.json").read_text(encoding="utf-8"))
    now = datetime.now(KST)
    topics = data["topics"]

    light = "\n".join(f"  --c-{t['id']}:{t['accent']};" for t in topics)
    dark = "\n".join(f"    --c-{t['id']}:{t['accent_dark']};" for t in topics)
    classes = "\n".join(f".t-{t['id']} {{ --accent:var(--c-{t['id']}); }}" for t in topics)

    flat = sorted(((it, t) for t in topics for it in t["items"]), key=lambda p: -p[0]["ts"])
    fresh = [p for p in flat if now.timestamp() - p[0]["ts"] <= 90 * 60][:5]
    label, note, picks = ("속보", "최근 90분 안에 들어온 기사", fresh) if fresh         else ("최신", "가장 최근에 들어온 기사", flat[:5])
    used = {it["link"] for it, _ in picks}

    breaking = "\n".join(
        f'        <li><div class="b-item t-{t["id"]}"><a class="b-title" href="{esc(it["link"])}" target="_blank" rel="noopener">{esc(it["title"])}</a><div class="b-tag-wrap"><span class="b-tag"><span class="swatch"></span>{esc(t["name"])}</span><span class="b-src">{esc(it["source"])}</span><span class="sep">·</span><span class="b-time" data-ts="{it["ts"]}">–</span></div></div></li>'
        for it, t in picks
    )

    # 오늘의 6줄 브리핑 (01, 02, 03 골드 넘버링 적용)
    brief_picks = []
    seen_brief_topics = set()
    for it, t in flat:
        if t["id"] not in seen_brief_topics and it["link"] not in used:
            brief_picks.append((it, t))
            seen_brief_topics.add(t["id"])
            if len(brief_picks) >= 6:
                break
    briefing = "\n".join(
        f'        <a class="brief-item t-{t["id"]}" href="{esc(it["link"])}" target="_blank" rel="noopener"><span class="brief-num">0{idx+1}</span><span class="brief-body"><span class="brief-meta"><span class="brief-tag"><span class="swatch"></span>{esc(t["name"])}</span></span><span class="brief-title">{esc(it["title"])}</span><span class="brief-foot"><span>{esc(it["source"])}</span><span class="sep">·</span><span data-ts="{it["ts"]}">–</span></span></span></a>'
        for idx, (it, t) in enumerate(brief_picks)
    )

    menu, details = [], []
    apt_link = '        <a class="m-btn m-link" href="/apt/" title="아파트 청약 일정·분양가·자격">청약</a>'
    for t in topics:
        n = t["fresh_1h"]
        badge = f'<span class="n">+{n}</span>' if n else ""
        menu.append(
            f'        <button class="m-btn t-{t["id"]}" type="button" role="tab" data-view="{t["id"]}" aria-selected="false"><span class="swatch"></span>{esc(t["name"])}{badge}</button>'
        )
        if t["name"] == "부동산":
            menu.append(apt_link)
    if apt_link not in menu:
        menu.append(apt_link)

    rest = [(it, t) for it, t in flat if it["link"] not in used]
    feed = "\n".join(
        f'          <li class="f-item" data-topic="{t["id"]}"><div class="f-row t-{t["id"]}"><span class="f-time" data-ts="{it["ts"]}">–</span><a class="f-title" href="{esc(it["link"])}" target="_blank" rel="noopener">{esc(it["title"])}</a><div class="f-meta-wrap"><span class="f-tag"><span class="swatch"></span>{esc(t["name"])}</span><span class="f-src">{esc(it["source"])}</span></div></div></li>'
        for it, t in rest
    )

    today = now.date()

    def bucket(ts):
        d = datetime.fromtimestamp(ts, KST)
        if now.timestamp() - ts <= 3600:
            return "지금 · 1시간 내"
        if d.date() == today:
            return "오늘"
        if d.date() == today - timedelta(days=1):
            return "어제"
        return "그 이전"

    for t in topics:
        rows, last = [], None
        for it in t["items"]:
            b = bucket(it["ts"])
            if b != last:
                rows.append(f'        <li class="group">{b}</li>')
                last = b
            is_new = now.timestamp() - it["ts"] <= 3600
            badge_html = '<span class="badge">NEW</span><span class="sep">·</span>' if is_new else ""
            rows.append(
                f'        <li class="d-item"><div class="row"><a class="row-title" href="{esc(it["link"])}" target="_blank" rel="noopener">{esc(it["title"])}</a><div class="row-meta">{badge_html}<span class="meta-chip">{esc(it["source"])}</span><span class="sep">·</span><span data-ts="{it["ts"]}">–</span></div></div></li>'
            )
        details.append(
            f'  <section class="detail card t-{t["id"]}" data-topic="{t["id"]}" aria-label="{esc(t["name"])}">\n    <div class="detail-head">\n      <span class="detail-name hl"><span class="swatch"></span>{esc(t["name"])}</span>\n      <span class="detail-stat"><b>{t["fresh_1h"]}</b>건 최근 1시간</span>\n      <span class="detail-stat"><b>{t["total"]}</b>건 오늘 수집</span>\n      <button class="pin-toggle" data-topic="{t["id"]}" type="button">☆ 핀 고정</button>\n    </div>\n    <ul class="d-list">\n' + "\n".join(rows) + "\n    </ul>\n  </section>"
        )

    details.append(render_fortune_html(now))

    popular_stocks = data.get("popular_stocks", {})
    domestic_stocks = popular_stocks.get("domestic", [])
    overseas_stocks = popular_stocks.get("overseas", [])

    def render_stock_list(stocks):
        if not stocks:
            return '        <li style="padding:24px; text-align:center; color:var(--ink-3); font-size:13px;">시세 정보를 불러오는 중입니다.</li>'
        rows = []
        for it in stocks:
            r = it["rank"]
            r_cls = f" r-{r}" if r <= 3 else ""
            r_str = f"0{r}" if r < 10 else str(r)
            chg_cls = "up" if it.get("is_up") else ("down" if it.get("is_down") else "flat")
            sign = "▲" if it.get("is_up") else ("▼" if it.get("is_down") else "")
            chg_text = it["chg"].replace("+", "").replace("-", "")
            chg_display = f"{sign}{chg_text}" if sign else chg_text
            rows.append(
                f'        <li class="stock-item"><a class="stock-link" href="{esc(it["link"])}" target="_blank" rel="noopener">'
                f'<span class="stock-rank{r_cls}">{r_str}</span>'
                f'<span class="stock-name">{esc(it["name"])}</span>'
                f'<span class="stock-price">{esc(it["price"])}</span>'
                f'<span class="stock-chg {chg_cls}">{esc(chg_display)}</span>'
                f'</a></li>'
            )
        return "\n".join(rows)

    stocks_domestic_html = render_stock_list(domestic_stocks)
    stocks_overseas_html = render_stock_list(overseas_stocks)


    subtitle = " · ".join(t["name"] for t in topics)
    topic_count = f"{len(topics)}개 갈래"

    out = PAGE.substitute(
        SWATCH_LIGHT=light, SWATCH_DARK=dark, TOPIC_CLASSES=classes,
        LIGHT_VARS=LIGHT_VARS, DARK_VARS=DARK_VARS, BREAKING_CLS=" is-breaking" if fresh else "",
        UPDATED_HM=now.strftime("%H:%M"), DATE_LONG=date_long(now),
        METALS=market_html(data.get("market")),
        SUBTITLE=subtitle,
        TOPIC_COUNT=topic_count,
        BRIEFING=briefing,
        MENU="\n".join(menu), BREAKING=breaking, APT_SUB=apt_summary(now),
        BREAKING_LABEL=label, BREAKING_NOTE=note, FEED=feed, TOTAL=len(flat), REST=len(rest),
        STOCKS_DOMESTIC=stocks_domestic_html, STOCKS_OVERSEAS=stocks_overseas_html,
        DETAILS="\n".join(details),
        NAMES=json.dumps({t["id"]: t["name"] for t in topics}, ensure_ascii=False),
        GEN_TS=int(now.timestamp()),
    )
    path = HERE / "dashboard.html"
    from contact_block import add_contact  # 2026-12-07 하단 문의
    out = add_contact(out)
    path.write_text(out, encoding="utf-8")
    print(f"렌더 완료: 브리핑 {len(brief_picks)} · 속보 {len(picks)} · 메뉴판 {len(topics)} · 전체흐름 {len(rest)} · 총 {len(flat)} (중복 0)")
    return path


if __name__ == "__main__":
    try:
        build()
    except Exception as e:
        print(f"! 렌더 중 오류 발생: {e}", file=sys.stderr)
        out = HERE / "dashboard.html"
        if not out.exists():
            raise
