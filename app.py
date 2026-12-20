
from flask import Flask, render_template_string, send_file
from pathlib import Path
import os

app = Flask(__name__)

# ---------------- VERCEL-SAFE AUTOMATIC LOGO PICKER ----------------
# Put your PNG logo beside app.py (or inside a folder named "public").
# The app automatically finds the exact logo filename or the first image file.
BASE_DIR = Path(__file__).resolve().parent
LOGO_FILENAME = "ee604653-7986-4743-9bb1-0fa045661c0f.png"
IMAGE_EXTENSIONS = ("*.png", "*.jpg", "*.jpeg", "*.webp")


def find_logo():
    search_dirs = [BASE_DIR / "public", BASE_DIR]

    # Prefer the exact filename supplied by the user.
    for folder in search_dirs:
        exact = folder / LOGO_FILENAME
        if exact.is_file():
            return exact

    # If the filename changes, automatically pick the first available image.
    for folder in search_dirs:
        if folder.is_dir():
            for pattern in IMAGE_EXTENSIONS:
                matches = sorted(folder.glob(pattern))
                if matches:
                    return matches[0]
    return None


LOGO_PATH = find_logo()


@app.route("/logo")
def logo():
    current_logo = find_logo()
    if current_logo and current_logo.is_file():
        return send_file(current_logo)
    return "Logo image not found. Add your PNG beside app.py or inside /public.", 404


# ---------------- WEBSITE ----------------
HTML = r"""
<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Autism Learn | Learning & Progress Portal</title>

<style>
:root {
    --blue:#91A9E8;
    --blue-dark:#637DBF;
    --pink:#EFB7C5;
    --pink-dark:#D991A5;
    --bg:#F8F5EF;
    --white:#FFFFFF;
    --mint:#A9CEC0;
    --lavender:#E8EAF7;
    --text:#303747;
    --muted:#777F8D;
    --cream:#F8F5EF;
}

* { box-sizing:border-box; margin:0; padding:0; }

body {
    font-family:'Segoe UI',Arial,sans-serif;
    background:var(--bg);
    color:var(--text);
}

/* SIDEBAR */
.sidebar {
    position:fixed;
    left:0; top:0;
    width:255px;
    height:100vh;
    padding:22px 16px;
    background:white;
    box-shadow:5px 0 25px rgba(60,60,100,.09);
    z-index:1000;
    display:flex;
    flex-direction:column;
    transition:.3s;
    overflow-y:auto;
}

.logo-area {
    display:flex;
    align-items:center;
    gap:12px;
    padding:5px 8px 23px;
    border-bottom:1px solid #F0E8EC;
    margin-bottom:22px;
}

.logo-area img,.logo-icon {
    width:48px;height:48px;
    object-fit:contain;
    border-radius:14px;
}

.logo-icon {
    background:var(--lavender);
    display:flex;
    align-items:center;
    justify-content:center;
    font-size:27px;
}

.logo-area h2 { color:var(--blue-dark);font-size:19px; }
.logo-area small { color:var(--muted);font-size:11px; }

.menu-label {
    font-size:11px;
    color:#A2A0AD;
    font-weight:bold;
    letter-spacing:1px;
    padding:0 12px;
    margin-bottom:12px;
}

.sidebar-menu { display:flex;flex-direction:column;gap:8px; }

.menu-btn {
    border:0;
    background:transparent;
    padding:13px 14px;
    border-radius:13px;
    display:flex;
    align-items:center;
    gap:13px;
    color:#69697D;
    font-size:14px;
    font-weight:600;
    cursor:pointer;
    text-align:left;
    width:100%;
    transition:.2s;
}

.menu-btn:hover {
    background:#FCEEF2;
    color:var(--blue-dark);
    transform:translateX(3px);
}

.menu-btn.active {
    background:linear-gradient(135deg,#8293E4,#6177D1);
    color:white;
    box-shadow:0 6px 0 #465DB4,0 10px 18px rgba(82,104,196,.22);
    transform:translateY(-2px);
}

.menu-icon { font-size:19px;width:24px;text-align:center; }

.sidebar-note {
    margin-top:auto;
    background:#FCEEF2;
    border-radius:15px;
    padding:15px;
    font-size:12px;
    line-height:1.6;
    color:var(--muted);
}

.sidebar-note strong {
    display:block;
    color:var(--blue-dark);
    margin-bottom:5px;
}

/* MAIN */
.main-content {
    margin-left:255px;
    padding:30px clamp(32px, 3.2vw, 64px) 55px;
    min-height:100vh;
    width:calc(100% - 255px);
}

@media(min-width:1400px) {
    .main-content { padding-left:58px; padding-right:58px; }
    .grid { grid-template-columns:repeat(3,minmax(220px,1fr)); }
    .activity-grid { grid-template-columns:repeat(3,minmax(220px,1fr)); }
    .page-heading h1 { font-size:30px; }
}

.topbar {
    display:flex;
    justify-content:space-between;
    align-items:center;
    margin-bottom:28px;
}

.topbar-left { display:flex;align-items:center;gap:14px; }
.topbar h2 { font-size:21px; }
.topbar p { color:var(--muted);font-size:13px;margin-top:4px; }

.hamburger {
    display:none;
    border:0;
    background:white;
    color:var(--blue-dark);
    font-size:23px;
    padding:8px 12px;
    border-radius:10px;
    cursor:pointer;
}

.profile {
    background:white;
    padding:8px 14px;
    border-radius:30px;
    display:flex;
    align-items:center;
    gap:9px;
    font-size:13px;
    box-shadow:0 5px 15px rgba(50,50,80,.08);
}

.profile-icon {
    background:var(--pink);
    border-radius:50%;
    width:32px;height:32px;
    display:flex;align-items:center;justify-content:center;
}

/* PAGES */
.page { display:none;animation:fadeIn .25s ease; }
.page.active { display:block; }

@keyframes fadeIn {
    from {opacity:0;transform:translateY(6px);}
    to {opacity:1;transform:translateY(0);}
}

.page-heading { margin-bottom:22px; }
.page-heading h1 { font-size:27px;margin-bottom:7px; }
.page-heading p { color:var(--muted);font-size:14px; }

/* 3D CARDS */
.card {
    background:white;
    border-radius:19px;
    padding:22px;
    box-shadow:
        0 5px 0 #E8DFE8,
        0 10px 22px rgba(65,60,95,.09);
    transition:transform .22s,box-shadow .22s;
}

.card:hover {
    transform:translateY(-4px);
    box-shadow:
        0 8px 0 #E8DFE8,
        0 16px 26px rgba(65,60,95,.12);
}

.grid {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:18px;
    margin-bottom:22px;
}

.stat-card { display:flex;align-items:center;gap:15px; }

.stat-icon {
    width:53px;height:53px;
    border-radius:16px;
    display:flex;align-items:center;justify-content:center;
    font-size:25px;
    box-shadow:inset 0 -4px 0 rgba(0,0,0,.05);
}

.stat-card h3 { font-size:23px;margin-bottom:3px; }
.stat-card p { color:var(--muted);font-size:12px; }

.blue-bg { background:#E8ECFC; }
.pink-bg { background:#FCE5E9; }
.mint-bg { background:#E4F1ED; }
.lavender-bg { background:#EEEAF9; }

/* HERO */
.hero {
    background:linear-gradient(120deg,#E8EAFE,#F9E3E9);
    border-radius:23px;
    padding:32px;
    display:flex;
    align-items:center;
    justify-content:space-between;
    gap:20px;
    margin-bottom:24px;
    box-shadow:0 7px 0 #E7D9E8,0 13px 25px rgba(70,60,100,.09);
}

.hero h1 { font-size:29px;margin-bottom:10px;color:#424F9C; }
.hero p { color:#68677C;line-height:1.7;font-size:14px;max-width:520px; }
.hero-art { font-size:75px;filter:drop-shadow(0 9px 5px rgba(60,50,90,.16)); }

/* 3D BUTTONS */
.btn {
    background:linear-gradient(135deg,#8193E5,#6278D3);
    color:white;
    border:0;
    padding:12px 21px;
    border-radius:12px;
    font-size:13px;
    font-weight:700;
    cursor:pointer;
    margin-top:15px;
    box-shadow:0 5px 0 #485EBA,0 8px 15px rgba(82,104,196,.18);
    transition:.15s;
}

.btn:hover { transform:translateY(-2px); }
.btn:active {
    transform:translateY(4px);
    box-shadow:0 1px 0 #485EBA;
}

.btn-pink {
    background:linear-gradient(135deg,#F7D0D5,#EBAFB9);
    color:#514052;
    box-shadow:0 5px 0 #D99DA8,0 8px 15px rgba(180,120,140,.13);
}

/* ACTIVITY CARDS */
.section-title { font-size:18px;margin-bottom:15px; }

.activity-grid {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:18px;
}

.activity-card {
    border-radius:19px;
    padding:21px;
    cursor:pointer;
    border:1px solid rgba(255,255,255,.8);
    box-shadow:0 6px 0 rgba(80,70,100,.09),0 12px 20px rgba(60,50,90,.07);
    transition:.2s;
}

.activity-card:hover {
    transform:translateY(-6px) rotateX(2deg);
    box-shadow:0 9px 0 rgba(80,70,100,.08),0 18px 25px rgba(60,50,90,.12);
}

.activity-card:active { transform:translateY(2px); }

.activity-card .emoji {
    font-size:39px;
    margin-bottom:12px;
    filter:drop-shadow(0 5px 3px rgba(50,50,80,.13));
}

.activity-card h3 { font-size:16px;margin-bottom:7px; }
.activity-card p { color:var(--muted);font-size:12px;line-height:1.6; }
.activity-card button {
    margin-top:13px;
    border:0;
    color:var(--blue-dark);
    background:transparent;
    font-weight:bold;
    cursor:pointer;
}

.pink-card { background:#FCE9EC; }
.blue-card { background:#E9ECFC; }
.mint-card { background:#E7F2EE; }
.lavender-card { background:#EFECF9; }
.cream-card { background:#F7F1EB; }

/* ROLE CARDS */
.role-grid {
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:18px;
}

.role-card {
    text-align:center;
    padding:27px 18px;
    border-radius:19px;
    background:white;
    box-shadow:0 6px 0 #E8DFE8,0 12px 20px rgba(60,50,90,.08);
}

.role-card .emoji { font-size:45px;margin-bottom:12px; }
.role-card p { color:var(--muted);font-size:13px;line-height:1.6;margin-top:8px; }

/* CHILD */
.child-welcome {
    background:linear-gradient(120deg,#E7ECFC,#FBE5EA);
    padding:25px;
    border-radius:19px;
    margin-bottom:20px;
    box-shadow:0 6px 0 #E6DCEB;
}

.child-welcome h2 { color:var(--blue-dark);margin-bottom:8px; }
.child-welcome p { color:var(--muted);font-size:14px; }

/* GAME */
.game-box {
    max-width:680px;
    margin:auto;
    text-align:center;
}

.game-emoji {
    font-size:78px;
    margin:20px 0;
    filter:drop-shadow(0 9px 5px rgba(50,50,80,.14));
}

.game-question { font-size:22px;margin:15px 0 20px; }

.listen-btn {
    background:linear-gradient(135deg,#F7D6DC,#EFB9C3);
    color:#594451;
    border:0;
    border-radius:14px;
    padding:12px 20px;
    font-weight:700;
    font-size:14px;
    cursor:pointer;
    box-shadow:0 5px 0 #D99DA8,0 8px 14px rgba(180,120,140,.13);
    transition:.15s;
}

.listen-btn:hover { transform:translateY(-2px); }
.listen-btn:active {
    transform:translateY(4px);
    box-shadow:0 1px 0 #D99DA8;
}

.options {
    display:grid;
    grid-template-columns:1fr 1fr;
    gap:13px;
    margin-top:20px;
}

.option-btn {
    border:2px solid #E8E5F0;
    background:#FAFAFE;
    border-radius:15px;
    padding:17px;
    font-size:16px;
    cursor:pointer;
    box-shadow:0 5px 0 #E5E1EC,0 8px 13px rgba(60,50,90,.06);
    transition:.15s;
}

.option-btn:hover {
    transform:translateY(-3px);
    border-color:var(--blue);
    background:#EEF0FC;
}

.option-btn:active {
    transform:translateY(3px);
    box-shadow:0 1px 0 #E5E1EC;
}

.option-btn:disabled { cursor:default;opacity:.9; }

.feedback {
    min-height:30px;
    margin-top:20px;
    font-weight:bold;
    color:var(--blue-dark);
}

.progress-track {
    height:10px;
    background:#EEEEF4;
    border-radius:20px;
    margin:15px 0;
    overflow:hidden;
}

.progress-fill {
    height:100%;
    background:var(--blue);
    width:0%;
    transition:.3s;
}

/* REPORT */
.progress-row { margin:18px 0; }
.progress-row div:first-child {
    display:flex;justify-content:space-between;
    font-size:13px;margin-bottom:8px;
}
.progress-bar {
    height:10px;background:#EEEEF4;
    border-radius:20px;overflow:hidden;
}
.progress-bar span {
    display:block;height:100%;
    background:var(--blue);border-radius:20px;
}

table { width:100%;border-collapse:collapse;margin-top:12px;font-size:13px; }
th,td { padding:13px 10px;text-align:left;border-bottom:1px solid #F0EDF0; }
th { color:var(--blue-dark);background:#F7F6FC; }

/* SETTINGS */
.form-group { margin:18px 0; }
.form-group label {
    display:block;margin-bottom:8px;font-size:13px;font-weight:600;
}
.form-group input {
    width:100%;max-width:400px;
    padding:12px;border:1px solid #E2DFE9;
    border-radius:10px;outline:none;font-size:14px;
}
.form-group input:focus { border-color:var(--blue); }

/* MOBILE */
.overlay {
    display:none;position:fixed;inset:0;
    background:rgba(35,35,55,.35);z-index:999;
}
.overlay.show { display:block; }

@media(max-width:900px) {
    .sidebar { transform:translateX(-100%); }
    .sidebar.open { transform:translateX(0); }
    .main-content { margin-left:0;padding:20px; }
    .hamburger { display:block; }
    .grid,.activity-grid,.role-grid { grid-template-columns:repeat(2,1fr); }
}

@media(max-width:600px) {
    .main-content { padding:15px; }
    .grid,.activity-grid,.role-grid { grid-template-columns:1fr; }
    .hero { padding:22px; }
    .hero h1 { font-size:23px; }
    .hero-art { font-size:45px; }
    .topbar h2 { font-size:17px; }
    .profile { padding:7px; }
    .profile span:last-child { display:none; }
    .options { grid-template-columns:1fr; }
}

.reduced-motion *, .reduced-motion *::before, .reduced-motion *::after { animation:none !important; transition:none !important; scroll-behavior:auto !important; }

@media(prefers-reduced-motion:reduce) {
    *,*::before,*::after {
        animation-duration:.01ms !important;
        transition-duration:.01ms !important;
        scroll-behavior:auto !important;
    }
}

@media print {
    .sidebar,.topbar,.btn,.overlay { display:none !important; }
    .main-content { margin:0;padding:0; }
    .page { display:none !important; }
    #reportPage { display:block !important; }
    body { background:white; }
}
</style>
</head>

<body>

<div class="overlay" id="overlay" onclick="closeSidebar()"></div>

<aside class="sidebar" id="sidebar">
    <div class="logo-area">
        <img src="/logo" onerror="this.style.display='none';document.getElementById('fallbackLogo').style.display='flex';">
        <div class="logo-icon" id="fallbackLogo" style="display:none;">🌈</div>
        <div><h2>Autism Learn</h2><small>Learn • Play • Grow</small></div>
    </div>

    <div class="menu-label">MAIN MENU</div>

    <nav class="sidebar-menu">
        <button class="menu-btn active" onclick="showPage('homePage',this)"><span class="menu-icon">🏠</span>Home</button>
        <button class="menu-btn" onclick="showPage('rolesPage',this)"><span class="menu-icon">👥</span>Choose Role</button>
        <button class="menu-btn" onclick="showPage('childPage',this)"><span class="menu-icon">🧒</span>Child Dashboard</button>
        <button class="menu-btn" onclick="showPage('activitiesPage',this)"><span class="menu-icon">🎮</span>Learning Games</button>
        <button class="menu-btn" onclick="showPage('parentPage',this)"><span class="menu-icon">👨‍👩‍👧</span>Parent Dashboard</button>
        <button class="menu-btn" onclick="showPage('therapistPage',this)"><span class="menu-icon">👩‍🏫</span>Therapist Dashboard</button>
        <button class="menu-btn" onclick="showPage('reportPage',this)"><span class="menu-icon">📊</span>Learning Report</button>
        <button class="menu-btn" onclick="showPage('guidancePage',this)"><span class="menu-icon">💡</span>Practice Guidance</button>
        <button class="menu-btn" onclick="showPage('insightsPage',this)"><span class="menu-icon">📈</span>Insights Dashboard</button>
        <button class="menu-btn" onclick="showPage('clinicalPage',this)"><span class="menu-icon">🩺</span>Clinical Report</button>
        <button class="menu-btn" onclick="showPage('calmPage',this)"><span class="menu-icon">🌿</span>Calm Space</button>
        <button class="menu-btn" onclick="showPage('settingsPage',this)"><span class="menu-icon">⚙️</span>Settings & Accessibility</button>
    </nav>

    <div class="sidebar-note">
        <strong>💗 A little progress every day!</strong>
        Every child learns at their own pace. Keep learning fun and positive.
    </div>
</aside>

<main class="main-content">

<header class="topbar">
    <div class="topbar-left">
        <button class="hamburger" onclick="toggleSidebar()">☰</button>
        <div>
            <h2 id="topTitle">Welcome to Autism Learn</h2>
            <p>A friendly space for learning and growth</p>
        </div>
    </div>
    <div class="profile">
        <span class="profile-icon">😊</span>
        <span id="profileName">Little Learner</span>
    </div>
</header>

<!-- HOME -->
<section class="page active" id="homePage">
    <div class="hero">
        <div>
            <h1>Learning is an Adventure! 🌈</h1>
            <p>Welcome to Autism Learn. Explore fun activities, discover new skills, and celebrate every little achievement.</p>
            <button class="btn" onclick="showPage('activitiesPage')">Start Learning →</button>
        </div>
        <div class="hero-art">🧸🌈</div>
    </div>

    <div class="grid">
        <div class="card stat-card"><div class="stat-icon blue-bg">⭐</div><div><h3 id="homeStars">0</h3><p>Stars Earned</p></div></div>
        <div class="card stat-card"><div class="stat-icon pink-bg">🎯</div><div><h3 id="homeAnswered">0</h3><p>Questions Answered</p></div></div>
        <div class="card stat-card"><div class="stat-icon mint-bg">🏆</div><div><h3 id="homeCorrect">0</h3><p>Correct Answers</p></div></div>
    </div>

    <h2 class="section-title">Explore Learning Activities</h2>
    <div class="activity-grid">
        <div class="activity-card pink-card" onclick="startGame('animals')"><div class="emoji">🐶</div><h3>Animal World</h3><p>Learn about different animals and their sounds.</p><button>Play Now →</button></div>
        <div class="activity-card blue-card" onclick="startGame('numbers')"><div class="emoji">🔢</div><h3>Number Fun</h3><p>Practice counting and recognizing numbers.</p><button>Play Now →</button></div>
        <div class="activity-card mint-card" onclick="startGame('colors')"><div class="emoji">🎨</div><h3>Color Magic</h3><p>Explore beautiful colors and identify them.</p><button>Play Now →</button></div>
    </div>
</section>

<!-- ROLES -->
<section class="page" id="rolesPage">
    <div class="page-heading"><h1>Choose Your Role 👋</h1><p>Select the dashboard you want to explore.</p></div>
    <div class="role-grid">
        <div class="role-card"><div class="emoji">🧒</div><h3>Child</h3><p>Enjoy interactive games and fun learning activities.</p><button class="btn" onclick="showPage('childPage')">Continue</button></div>
        <div class="role-card"><div class="emoji">👨‍👩‍👧</div><h3>Parent</h3><p>View learning progress and achievements.</p><button class="btn btn-pink" onclick="showPage('parentPage')">Continue</button></div>
        <div class="role-card"><div class="emoji">👩‍🏫</div><h3>Therapist</h3><p>Explore learning activities and progress information.</p><button class="btn" onclick="showPage('therapistPage')">Continue</button></div>
    </div>
</section>

<!-- CHILD -->
<section class="page" id="childPage">
    <div class="page-heading"><h1>My Learning Space 🌟</h1><p>Let's learn something new today!</p></div>
    <div class="child-welcome"><h2>Hello, <span class="learnerName">Little Learner</span>! 👋</h2><p>You are doing great. Choose an activity and have fun!</p></div>
    <div class="grid">
        <div class="card stat-card"><div class="stat-icon pink-bg">⭐</div><div><h3 id="childStars">0</h3><p>My Stars</p></div></div>
        <div class="card stat-card"><div class="stat-icon blue-bg">📝</div><div><h3 id="childAnswered">0</h3><p>Questions</p></div></div>
        <div class="card stat-card"><div class="stat-icon mint-bg">🌈</div><div><h3 id="childCorrect">0</h3><p>Correct Answers</p></div></div>
    </div>
    <h2 class="section-title">Choose Your Activity</h2>
    <div class="activity-grid" id="childActivities"></div>
</section>

<!-- ACTIVITIES -->
<section class="page" id="activitiesPage">
    <div class="page-heading"><h1>Learning Games 🎮</h1><p>Choose a game to practice different skills.</p></div>
    <div class="activity-grid" id="allActivities"></div>
</section>

<!-- GAME -->
<section class="page" id="gamePage">
    <div class="card game-box">
        <h2 id="gameTitle">Learning Game</h2>
        <div class="progress-track"><div class="progress-fill" id="gameProgress"></div></div>
        <p id="questionNumber">Question 1 of 5</p>
        <div class="game-emoji" id="gameEmoji">🐶</div>
        <h2 class="game-question" id="gameQuestion">Which animal says woof?</h2>

        <button class="listen-btn" onclick="listenQuestion()">🔊 Listen to Question</button>

        <div class="options" id="gameOptions"></div>
        <div class="feedback" id="feedback"></div>
        <button class="btn" id="nextButton" onclick="nextQuestion()" style="display:none;">Next Question →</button>
        <br>
        <button class="btn btn-pink" onclick="showPage('activitiesPage')">Back to Activities</button>
    </div>
</section>

<!-- PARENT -->
<section class="page" id="parentPage">
    <div class="page-heading"><h1>Parent Dashboard 👨‍👩‍👧</h1><p>Track learning activities and celebrate progress.</p></div>
    <div class="grid">
        <div class="card stat-card"><div class="stat-icon blue-bg">⭐</div><div><h3 id="parentStars">0</h3><p>Total Stars</p></div></div>
        <div class="card stat-card"><div class="stat-icon pink-bg">📝</div><div><h3 id="parentAnswered">0</h3><p>Questions Attempted</p></div></div>
        <div class="card stat-card"><div class="stat-icon mint-bg">🏆</div><div><h3 id="parentCorrect">0</h3><p>Correct Answers</p></div></div>
    </div>
    <div class="card">
        <h2 class="section-title">Learning Progress</h2>
        <div class="progress-row"><div><span>Questions Completed</span><strong id="parentProgressText">0%</strong></div><div class="progress-bar"><span id="parentProgressBar" style="width:0%"></span></div></div>
        <p style="font-size:13px;color:var(--muted);line-height:1.7;">Encourage your child with positive feedback, short learning sessions, and regular breaks. Every child has a unique learning pace.</p>
    </div>
</section>

<!-- THERAPIST -->
<section class="page" id="therapistPage">
    <div class="page-heading"><h1>Therapist Dashboard 👩‍🏫</h1><p>Learning activity overview and practice information.</p></div>
    <div class="grid">
        <div class="card stat-card"><div class="stat-icon blue-bg">📚</div><div><h3>6</h3><p>Learning Categories</p></div></div>
        <div class="card stat-card"><div class="stat-icon pink-bg">📝</div><div><h3 id="therapistAnswered">0</h3><p>Questions Attempted</p></div></div>
        <div class="card stat-card"><div class="stat-icon mint-bg">⭐</div><div><h3 id="therapistStars">0</h3><p>Stars Earned</p></div></div>
    </div>
    <div class="card">
        <h2 class="section-title">Available Learning Areas</h2>
        <table>
            <tr><th>Category</th><th>Learning Focus</th></tr>
            <tr><td>ABC Adventure</td><td>Letter recognition</td></tr>
            <tr><td>Number Fun</td><td>Number recognition</td></tr>
            <tr><td>Animal World</td><td>Animal identification</td></tr>
            <tr><td>Color Magic</td><td>Color recognition</td></tr>
            <tr><td>Daily Objects</td><td>Object identification</td></tr>
            <tr><td>Emotions</td><td>Basic emotion recognition</td></tr>
        </table>
    </div>
</section>

<!-- REPORT -->
<section class="page" id="reportPage">
    <div class="page-heading"><h1>Learning Report 📊</h1><p>A summary of learning activity in this browser session.</p></div>
    <div class="grid">
        <div class="card stat-card"><div class="stat-icon blue-bg">⭐</div><div><h3 id="reportStars">0</h3><p>Stars Earned</p></div></div>
        <div class="card stat-card"><div class="stat-icon pink-bg">📝</div><div><h3 id="reportAnswered">0</h3><p>Questions Answered</p></div></div>
        <div class="card stat-card"><div class="stat-icon mint-bg">🏆</div><div><h3 id="reportCorrect">0</h3><p>Correct Answers</p></div></div>
    </div>
    <div class="card">
        <h2 class="section-title">Learning Summary</h2>
        <p style="color:var(--muted);font-size:13px;line-height:1.7;">This report displays practice activity recorded during the current browser session. It is an educational progress summary, not a clinical or diagnostic assessment.</p>
        <div style="margin-top:18px;"><strong>Accuracy:</strong> <span id="accuracyText">0%</span></div>
        <button class="btn" onclick="window.print()">🖨️ Print / Save as PDF</button>
    </div>
</section>

<!-- SETTINGS -->
<section class="page" id="settingsPage">
    <div class="page-heading"><h1>Settings ⚙️</h1><p>Personalize the learning experience.</p></div>
    <div class="card">
        <h2 class="section-title">Learner Settings</h2>
        <div class="form-group"><label>Child's Name</label><input type="text" id="nameInput" placeholder="Enter learner name"></div>
        <button class="btn" onclick="saveName()">Save Changes</button>
        <div class="form-group">
            <label>Speech Support</label>
            <p style="font-size:13px;color:var(--muted);">Test the browser's text-to-speech feature.</p>
            <button class="btn btn-pink" onclick="speak('Hello! Welcome to Autism Learn.')">🔊 Test Speech</button>
        </div>
        <div class="form-group">
            <label>Accessibility</label>
            <label style="display:flex;align-items:center;gap:10px;font-weight:500;"><input type="checkbox" onchange="document.body.style.fontSize=this.checked?'18px':'';"> Larger text</label>
            <label style="display:flex;align-items:center;gap:10px;font-weight:500;margin-top:10px;"><input type="checkbox" onchange="document.body.classList.toggle('reduced-motion',this.checked);"> Reduce animations</label>
        </div>
        <div class="form-group">
            <label>About Autism Learn</label>
            <p style="font-size:13px;color:var(--muted);line-height:1.7;">An educational learning platform with simple and interactive practice activities.</p>
        </div>
    </div>
</section>

<!-- PRACTICE GUIDANCE -->
<section class="page" id="guidancePage">
    <div class="page-heading"><h1>AI Practice Guidance 💡</h1><p>Simple activity suggestions based on the learner's practice in this session.</p></div>
    <div class="grid">
        <div class="card"><div class="stat-icon mint-bg">🎯</div><h2 style="margin:14px 0 8px;">Keep sessions short</h2><p style="color:var(--muted);line-height:1.7;font-size:14px;">Try a short activity, offer a break, and return when the learner is ready.</p></div>
        <div class="card"><div class="stat-icon pink-bg">🌟</div><h2 style="margin:14px 0 8px;">Celebrate effort</h2><p style="color:var(--muted);line-height:1.7;font-size:14px;">Use encouraging feedback for attempts as well as correct answers.</p></div>
        <div class="card"><div class="stat-icon blue-bg">🔁</div><h2 style="margin:14px 0 8px;">Practice with repetition</h2><p style="color:var(--muted);line-height:1.7;font-size:14px;">Repeat familiar categories before introducing a new skill.</p></div>
    </div>
    <div class="card"><h2 class="section-title">Suggested next activity</h2><p id="guidanceText" style="color:var(--muted);line-height:1.8;">Start with Animal World or Color Magic, then review the learning summary.</p><button class="btn" onclick="startGame('animals')">Start suggested practice →</button></div>
    <p style="font-size:12px;color:var(--muted);margin-top:14px;">These are general educational suggestions, not AI-generated clinical advice or a diagnosis.</p>
</section>

<!-- INSIGHTS -->
<section class="page" id="insightsPage">
    <div class="page-heading"><h1>Insights Dashboard 📈</h1><p>Review learning activity and session performance.</p></div>
    <div class="card" style="margin-bottom:20px;">
        <div style="display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;"><h2 class="section-title" style="margin:0;">Performance Overview</h2><div style="display:flex;gap:8px;flex-wrap:wrap;"><button class="btn" style="margin:0;" onclick="setInsightRange('7 Days')">7 Days</button><button class="btn btn-pink" style="margin:0;" onclick="setInsightRange('30 Days')">30 Days</button><button class="btn" style="margin:0;" onclick="setInsightRange('All Time')">All Time</button></div></div>
        <p id="insightRange" style="color:var(--muted);font-size:13px;margin-top:12px;">Current browser session • All Time</p>
    </div>
    <div class="grid">
        <div class="card stat-card"><div class="stat-icon blue-bg">📝</div><div><h3 id="insightAnswered">0</h3><p>Questions Answered</p></div></div>
        <div class="card stat-card"><div class="stat-icon mint-bg">🎯</div><div><h3 id="insightAccuracy">0%</h3><p>Accuracy</p></div></div>
        <div class="card stat-card"><div class="stat-icon pink-bg">⭐</div><div><h3 id="insightStars">0</h3><p>Stars Earned</p></div></div>
    </div>
    <div class="card"><h2 class="section-title">Accuracy Graph</h2><div style="height:190px;display:flex;align-items:end;gap:16px;padding:15px 8px 0;border-bottom:1px solid #E9E6ED;"><div style="flex:1;text-align:center;"><div id="accuracyBar" style="height:12px;background:#A9CEC0;border-radius:10px 10px 0 0;"></div><small>Accuracy</small></div><div style="flex:1;text-align:center;"><div id="attemptBar" style="height:12px;background:#91A9E8;border-radius:10px 10px 0 0;"></div><small>Practice</small></div><div style="flex:1;text-align:center;"><div id="correctBar" style="height:12px;background:#EFB7C5;border-radius:10px 10px 0 0;"></div><small>Correct</small></div></div><p style="font-size:12px;color:var(--muted);margin-top:12px;">Bars reflect current session totals; historical daily records are not stored by this demo.</p></div>
    <div class="card" style="margin-top:20px;"><h2 class="section-title">Behavioral & Sensory Notes</h2><textarea id="sensoryNotes" rows="4" style="width:100%;padding:14px;border:1px solid #E2DFE9;border-radius:12px;font:inherit;resize:vertical;" placeholder="Add optional observations for this session..."></textarea><p style="font-size:12px;color:var(--muted);margin-top:8px;">Notes stay in this page only and are not saved to a database.</p></div>
</section>

<!-- CLINICAL REPORT -->
<section class="page" id="clinicalPage">
    <div class="page-heading"><h1>Clinical Assessment Report 🩺</h1><p>Structured report template for authorized parent/therapist review.</p></div>
    <div class="card">
        <h2 class="section-title">Patient Summary</h2>
        <div class="form-group"><label>Learner Name</label><input id="clinicalName" type="text" placeholder="Enter learner name"></div>
        <div class="form-group"><label>Assessment Date</label><input id="clinicalDate" type="date"></div>
        <div class="form-group"><label>Diagnosis / Referral Information</label><textarea id="clinicalDiagnosis" rows="3" style="width:100%;padding:12px;border:1px solid #E2DFE9;border-radius:10px;font:inherit;" placeholder="Enter information provided by a qualified professional"></textarea></div>
        <div class="form-group"><label>Clinical Findings</label><textarea id="clinicalFindings" rows="4" style="width:100%;padding:12px;border:1px solid #E2DFE9;border-radius:10px;font:inherit;" placeholder="Record professional observations"></textarea></div>
        <div class="form-group"><label>Therapist Remarks</label><textarea id="therapistRemarks" rows="4" style="width:100%;padding:12px;border:1px solid #E2DFE9;border-radius:10px;font:inherit;" placeholder="Add therapist remarks"></textarea></div>
        <p style="font-size:12px;color:var(--muted);line-height:1.6;">This is a blank documentation template. It does not diagnose autism or generate clinical findings. Only a qualified professional should complete clinical sections.</p>
        <button class="btn" onclick="window.print()">📄 Export / Print PDF</button>
    </div>
</section>

<!-- CALM SPACE -->
<section class="page" id="calmPage">
    <div class="page-heading"><h1>Calm Space 🌿</h1><p>A quiet pause with a simple breathing activity.</p></div>
    <div class="card" style="text-align:center;padding:45px 25px;">
        <div id="breathingCircle" style="width:150px;height:150px;margin:10px auto 25px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#D8EBDD,#A9CEC0);box-shadow:0 12px 25px rgba(100,140,120,.2);display:flex;align-items:center;justify-content:center;font-size:20px;color:#405D51;transition:transform 4s ease;">Breathe</div>
        <h2 id="breathingText">Ready when you are</h2><p style="color:var(--muted);margin:12px 0;">Follow the circle gently. Stop whenever you want.</p>
        <button class="btn" onclick="startBreathing()">Start breathing</button><button class="btn btn-pink" onclick="stopBreathing()">Stop</button>
    </div>
</section>

</main>

<script>
/* NAVIGATION */
const titles = {
    homePage:"Welcome to Autism Learn",
    rolesPage:"Choose Your Role",
    childPage:"Child Dashboard",
    activitiesPage:"Learning Games",
    gamePage:"Learning Activity",
    parentPage:"Parent Dashboard",
    therapistPage:"Therapist Dashboard",
    reportPage:"Learning Report",
    guidancePage:"AI Practice Guidance",
    insightsPage:"Insights Dashboard",
    clinicalPage:"Clinical Assessment Report",
    calmPage:"Calm Space",
    settingsPage:"Settings & Accessibility"
};

function showPage(id, clicked) {
    document.querySelectorAll(".page").forEach(p=>p.classList.remove("active"));
    document.getElementById(id).classList.add("active");
    document.getElementById("topTitle").textContent=titles[id] || "Autism Learn";

    document.querySelectorAll(".menu-btn").forEach(b=>b.classList.remove("active"));

    if(clicked) {
        clicked.classList.add("active");
    } else {
        const btn=document.querySelector('.menu-btn[onclick*="'+id+'"]');
        if(btn) btn.classList.add("active");
    }

    closeSidebar();
    updateDashboard();
    window.scrollTo({top:0,behavior:"smooth"});
}

function toggleSidebar() {
    document.getElementById("sidebar").classList.toggle("open");
    document.getElementById("overlay").classList.toggle("show");
}

function closeSidebar() {
    document.getElementById("sidebar").classList.remove("open");
    document.getElementById("overlay").classList.remove("show");
}

/* LEARNER NAME */
let learnerName="Little Learner";

function saveName() {
    const value=document.getElementById("nameInput").value.trim();
    if(!value) {
        alert("Please enter a name first.");
        return;
    }
    learnerName=value;
    document.getElementById("profileName").textContent=value;
    document.querySelectorAll(".learnerName").forEach(el=>el.textContent=value);
    alert("Learner name updated!");
}

/* QUESTION BANK */
const bank = {
    animals:{
        title:"Animal World 🐶",
        questions:[
            {emoji:"🐶",q:"Which animal says Woof?",options:["Cat","Dog","Cow","Lion"],answer:"Dog"},
            {emoji:"🐱",q:"Which animal says Meow?",options:["Dog","Horse","Cat","Duck"],answer:"Cat"},
            {emoji:"🐄",q:"Which animal gives us milk?",options:["Cow","Lion","Tiger","Fox"],answer:"Cow"},
            {emoji:"🦁",q:"Which animal is called the king of the jungle?",options:["Rabbit","Lion","Sheep","Goat"],answer:"Lion"},
            {emoji:"🐘",q:"Which animal has a long trunk?",options:["Elephant","Cat","Dog","Horse"],answer:"Elephant"}
        ]
    },
    numbers:{
        title:"Number Fun 🔢",
        questions:[
            {emoji:"1️⃣",q:"What number is this: 1?",options:["One","Two","Three","Four"],answer:"One"},
            {emoji:"2️⃣",q:"What number is this: 2?",options:["Five","Two","Seven","One"],answer:"Two"},
            {emoji:"🔺",q:"How many sides does a triangle have?",options:["Two","Four","Three","Five"],answer:"Three"},
            {emoji:"4️⃣",q:"What comes after 3?",options:["2","4","6","1"],answer:"4"},
            {emoji:"5️⃣",q:"What number comes after 4?",options:["3","5","7","2"],answer:"5"}
        ]
    },
    colors:{
        title:"Color Magic 🎨",
        questions:[
            {emoji:"🍎",q:"What color is an apple usually?",options:["Blue","Red","Black","Purple"],answer:"Red"},
            {emoji:"🍌",q:"What color is a banana?",options:["Yellow","Pink","Blue","Green"],answer:"Yellow"},
            {emoji:"🌿",q:"What color are most leaves?",options:["Red","White","Green","Black"],answer:"Green"},
            {emoji:"☁️",q:"What color are clouds usually?",options:["White","Orange","Purple","Brown"],answer:"White"},
            {emoji:"🌊",q:"What color is the sea often shown as?",options:["Pink","Blue","Yellow","Red"],answer:"Blue"}
        ]
    },
    abc:{
        title:"ABC Adventure 🔤",
        questions:[
            {emoji:"🍎",q:"A is for?",options:["Apple","Ball","Cat","Dog"],answer:"Apple"},
            {emoji:"⚽",q:"B is for?",options:["Apple","Ball","Fish","Lion"],answer:"Ball"},
            {emoji:"🐱",q:"C is for?",options:["Dog","Cat","Elephant","Sun"],answer:"Cat"},
            {emoji:"🐶",q:"D is for?",options:["Dog","Apple","Ball","Fish"],answer:"Dog"},
            {emoji:"🐘",q:"E is for?",options:["Cat","Elephant","Lion","Duck"],answer:"Elephant"}
        ]
    },
    objects:{
        title:"Daily Objects 🏠",
        questions:[
            {emoji:"🪥",q:"What do we use to brush our teeth?",options:["Spoon","Toothbrush","Cup","Book"],answer:"Toothbrush"},
            {emoji:"📚",q:"What do we use to read?",options:["Book","Ball","Shoe","Plate"],answer:"Book"},
            {emoji:"🪑",q:"What do we sit on?",options:["Table","Chair","Door","Lamp"],answer:"Chair"},
            {emoji:"✏️",q:"What do we use to write?",options:["Pencil","Cup","Shoe","Ball"],answer:"Pencil"},
            {emoji:"⏰",q:"What tells us the time?",options:["Clock","Bag","Plate","Toy"],answer:"Clock"}
        ]
    },
    emotions:{
        title:"Emotions 😊",
        questions:[
            {emoji:"😊",q:"Which face looks happy?",options:["😊","😢","😡","😴"],answer:"😊"},
            {emoji:"😢",q:"Which face looks sad?",options:["😄","😢","😍","😎"],answer:"😢"},
            {emoji:"😡",q:"Which face looks angry?",options:["😊","😴","😡","🥰"],answer:"😡"},
            {emoji:"😴",q:"Which face looks sleepy?",options:["😎","😴","😄","😡"],answer:"😴"},
            {emoji:"😍",q:"Which face shows love?",options:["😡","😢","😍","😴"],answer:"😍"}
        ]
    }
};

/* BUILD ACTIVITY CARDS */
const activityInfo = [
    ["animals","🐶","Animal World","Learn about animals.","pink-card"],
    ["numbers","🔢","Number Fun","Practice counting.","blue-card"],
    ["colors","🎨","Color Magic","Explore colors.","mint-card"],
    ["abc","🔤","ABC Adventure","Learn letters and words.","lavender-card"],
    ["objects","🏠","Daily Objects","Recognize everyday objects.","cream-card"],
    ["emotions","😊","Emotions","Learn about feelings.","pink-card"]
];

function buildActivities(target) {
    document.getElementById(target).innerHTML=activityInfo.map(a=>
        `<div class="activity-card ${a[4]}" onclick="startGame('${a[0]}')">
        <div class="emoji">${a[1]}</div><h3>${a[2]}</h3>
        <p>${a[3]}</p><button>Play Now →</button></div>`
    ).join("");
}

buildActivities("allActivities");
buildActivities("childActivities");

/* SPEECH */
function speak(message) {
    if(!("speechSynthesis" in window)) {
        alert("Speech support is not available in this browser.");
        return;
    }
    window.speechSynthesis.cancel();
    const utterance=new SpeechSynthesisUtterance(message);
    utterance.rate=0.85;
    utterance.pitch=1;
    window.speechSynthesis.speak(utterance);
}

function listenQuestion() {
    if(!currentGame) return;
    const question=currentGame.questions[currentQuestion];
    speak(question.q);
}

/* GAME */
let currentGame=null;
let currentCategory=null;
let currentQuestion=0;
let answeredCurrent=false;
let questionsAnswered=0;
let correctAnswers=0;
let stars=0;

function startGame(category) {
    currentCategory=category;
    currentGame=bank[category];
    currentQuestion=0;
    showPage("gamePage");
    document.getElementById("gameTitle").textContent=currentGame.title;
    loadQuestion();
}

function loadQuestion() {
    const q=currentGame.questions[currentQuestion];
    answeredCurrent=false;

    document.getElementById("gameEmoji").textContent=q.emoji;
    document.getElementById("gameQuestion").textContent=q.q;
    document.getElementById("questionNumber").textContent=
        "Question "+(currentQuestion+1)+" of "+currentGame.questions.length;

    document.getElementById("gameProgress").style.width=
        (currentQuestion/currentGame.questions.length*100)+"%";

    document.getElementById("feedback").textContent="";
    document.getElementById("nextButton").style.display="none";

    const area=document.getElementById("gameOptions");
    area.innerHTML="";

    q.options.forEach(option=>{
        const btn=document.createElement("button");
        btn.className="option-btn";
        btn.textContent=option;
        btn.onclick=()=>checkAnswer(option,btn);
        area.appendChild(btn);
    });
}

function checkAnswer(selected,button) {
    if(answeredCurrent) return;

    answeredCurrent=true;
    questionsAnswered++;

    const q=currentGame.questions[currentQuestion];

    document.querySelectorAll(".option-btn").forEach(btn=>btn.disabled=true);

    if(selected===q.answer) {
        correctAnswers++;
        stars++;
        document.getElementById("feedback").textContent="🌟 Excellent! Correct Answer!";
        button.style.background="#E3F3EB";
        button.style.borderColor="#A3C6BE";
        speak("Excellent! Correct answer!");
    } else {
        document.getElementById("feedback").textContent=
            "💗 Good try! Correct answer: "+q.answer;
        button.style.background="#FCE5E9";
        button.style.borderColor="#EAAAB5";
        speak("Good try! The correct answer is "+q.answer);
    }

    updateDashboard();

    const next=document.getElementById("nextButton");
    next.style.display="inline-block";
    next.textContent=currentQuestion===currentGame.questions.length-1
        ?"Finish Game ✓":"Next Question →";
}

function nextQuestion() {
    if(!answeredCurrent) return;

    if(currentQuestion<currentGame.questions.length-1) {
        currentQuestion++;
        loadQuestion();
    } else {
        document.getElementById("gameTitle").textContent="Great Job! 🎉";
        document.getElementById("gameEmoji").textContent="🏆";
        document.getElementById("gameQuestion").textContent="You completed this activity!";
        document.getElementById("gameOptions").innerHTML=
            "<p style='grid-column:1/-1;color:#77778A;'>Keep practicing and learning every day!</p>";
        document.getElementById("questionNumber").textContent="Activity Completed";
        document.getElementById("gameProgress").style.width="100%";
        document.getElementById("feedback").textContent="⭐ You earned stars for your effort!";
        document.getElementById("nextButton").style.display="none";
        speak("Great job! You completed this activity!");
    }
}


/* EXTRA WEB DASHBOARDS */
function setInsightRange(range) {
    document.getElementById("insightRange").textContent="Current browser session • "+range;
    updateDashboard();
}
let breathingTimer=null;
function startBreathing() {
    stopBreathing();
    const circle=document.getElementById("breathingCircle");
    const label=document.getElementById("breathingText");
    let inhale=true;
    label.textContent="Breathe in gently";
    circle.style.transform="scale(1.25)";
    breathingTimer=setInterval(()=>{
        inhale=!inhale;
        label.textContent=inhale?"Breathe in gently":"Breathe out slowly";
        circle.style.transform=inhale?"scale(1.25)":"scale(0.88)";
    },4000);
}
function stopBreathing() {
    if(breathingTimer) clearInterval(breathingTimer);
    breathingTimer=null;
    const circle=document.getElementById("breathingCircle");
    const label=document.getElementById("breathingText");
    if(circle) circle.style.transform="scale(1)";
    if(label) label.textContent="Ready when you are";
}

/* DASHBOARD */
function updateDashboard() {
    const accuracy=questionsAnswered
        ?Math.round(correctAnswers/questionsAnswered*100):0;

    const progress=Math.min(100,questionsAnswered*5);

    const values={
        homeStars:stars,homeAnswered:questionsAnswered,homeCorrect:correctAnswers,
        childStars:stars,childAnswered:questionsAnswered,childCorrect:correctAnswers,
        parentStars:stars,parentAnswered:questionsAnswered,parentCorrect:correctAnswers,
        therapistStars:stars,therapistAnswered:questionsAnswered,
        reportStars:stars,reportAnswered:questionsAnswered,reportCorrect:correctAnswers
    };

    Object.entries(values).forEach(([id,value])=>{
        const el=document.getElementById(id);
        if(el) el.textContent=value;
    });

    document.getElementById("parentProgressText").textContent=progress+"%";
    document.getElementById("parentProgressBar").style.width=progress+"%";
    document.getElementById("accuracyText").textContent=accuracy+"%";

    const ia=document.getElementById("insightAnswered");
    if(ia) ia.textContent=questionsAnswered;
    const ic=document.getElementById("insightAccuracy");
    if(ic) ic.textContent=accuracy+"%";
    const is=document.getElementById("insightStars");
    if(is) is.textContent=stars;
    const ab=document.getElementById("accuracyBar");
    if(ab) ab.style.height=Math.max(12,accuracy*1.35)+"px";
    const at=document.getElementById("attemptBar");
    if(at) at.style.height=Math.max(12,Math.min(100,questionsAnswered*10))*1.35+"px";
    const cb=document.getElementById("correctBar");
    if(cb) cb.style.height=Math.max(12,Math.min(100,correctAnswers*10))*1.35+"px";
}

updateDashboard();
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)


# Vercel detects this top-level Flask object automatically: app
