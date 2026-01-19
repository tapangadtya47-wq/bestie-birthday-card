# ===============================
# CUSTOMIZE ONLY THIS PART
# ===============================

# Center card main name
bestie_name = "Your Bestie"

# Messages that will scroll in center card
messages = [
    "💖 You are the most special person in my life 💖",
    "😊 Always keep smiling and shining 😊",
    "🌸 Every moment with you is unforgettable 🌸",
    "🎂 Happy Birthday to the most amazing bestie 🎂",
    "🎉 May all your dreams come true 🎉"
]

# Background names to float in subtle opacity
background_names = [
    "Bestie", "Friend", "Buddy", "Partner-in-crime", "Pal"
]

# ===============================
# DO NOT TOUCH BELOW
# ===============================

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Happy Birthday {{BESTIE_NAME}}</title>
<style>
body{
    margin:0;
    padding:0;
    overflow:hidden;
    height:100vh;
    font-family:'Comic Sans MS','Segoe UI',sans-serif;
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    color:white;
}

/* Center card styling */
.center-card{
    position:absolute;
    top:50%;
    left:50%;
    transform:translate(-50%,-50%);
    background: rgba(255,255,255,0.08);
    border-radius:25px;
    padding: 40px 50px;
    text-align:center;
    width:90%;
    max-width:450px;
    box-shadow: 0 0 40px rgba(255,105,180,0.5);
    backdrop-filter: blur(8px);
    animation: pop 1.2s ease;
}

@keyframes pop{
    from{transform:translate(-50%,-50%) scale(0.5);opacity:0;}
    to{transform:translate(-50%,-50%) scale(1);opacity:1;}
}

.center-card h1{
    font-size:2.8em;
    margin-bottom:10px;
    color:#ff77aa;
    text-shadow:0 0 25px hotpink;
}

.message-box{
    margin-top:20px;
    font-size:1.2em;
    line-height:1.8em;
    height:140px;
    overflow:hidden;
    position:relative;
}

/* Scroll animation for messages */
.scroll-message{
    position:absolute;
    width:100%;
    animation: scrollUp 15s linear infinite;
}

@keyframes scrollUp{
    0%{top:100%;}
    100%{top:-100%;}
}

/* Hearts & Roses */
.heart, .rose{
    position:absolute;
    pointer-events:none;
    font-size:20px;
    animation: floatUp 6s linear infinite;
}

@keyframes floatUp{
    from{transform:translateY(100vh); opacity:1;}
    to{transform:translateY(-10vh); opacity:0;}
}

/* Background names */
.bg-name{
    position:absolute;
    font-size:35px;
    color:rgba(255,255,255,0.08);
    white-space:nowrap;
    animation: moveSide 20s linear infinite;
}

@keyframes moveSide{
    from{left:-200px;}
    to{left:100vw;}
}
</style>
</head>

<body>

<!-- Center card -->
<div class="center-card">
<h1>🎂 Happy Birthday 🎂</h1>
<h2>💖 {{BESTIE_NAME}} 💖</h2>
<div class="message-box">
    <div class="scroll-message">
        {{MESSAGES}}
    </div>
</div>
</div>

<script>
// Floating hearts and roses
function createElement(className, inner){
    let el=document.createElement("div");
    el.className=className;
    el.innerHTML=inner;
    el.style.left=Math.random()*100+"vw";
    el.style.fontSize=(Math.random()*25+15)+"px";
    document.body.appendChild(el);
    setTimeout(()=>el.remove(),6000);
}

// Hearts and Roses interval
setInterval(()=>{ createElement("heart","❤️"); }, 300);
setInterval(()=>{ createElement("rose","🌹"); }, 700);

// Background names floating
let bgNames = {{BG_NAMES}};
setInterval(()=>{
    let n=document.createElement("div");
    n.className="bg-name";
    n.innerHTML=bgNames[Math.floor(Math.random()*bgNames.length)];
    n.style.top=Math.random()*100+"vh";
    document.body.appendChild(n);
    setTimeout(()=>n.remove(),20000);
},900);

</script>

</body>
</html>
"""

# Prepare messages HTML with <br>
msg_html = "<br>".join(messages)

# Replace placeholders
html_final = html_template.replace("{{BESTIE_NAME}}", bestie_name)
html_final = html_final.replace("{{MESSAGES}}", msg_html)
html_final = html_final.replace("{{BG_NAMES}}", str(background_names))

# Save HTML file
with open("index.html","w",encoding="utf-8") as f:
    f.write(html_final)

print("🔥 Professional animated birthday card ready: index.html")
print("▶️ Double-click index.html to view or upload to GitHub Pages")


# ===============================
# CUSTOMIZE ONLY THIS PART
# ===============================

# Center card main name
bestie_name = "Your Bestie"

# Messages that will scroll in center card
messages = [
    "💖 You are the most special person in my life 💖",
    "😊 Always keep smiling and shining 😊",
    "🌸 Every moment with you is unforgettable 🌸",
    "🎂 Happy Birthday to the most amazing bestie 🎂",
    "🎉 May all your dreams come true 🎉"
]

# Background names to float in subtle opacity
background_names = [
    "Bestie", "Friend", "Buddy", "Partner-in-crime", "Pal"
]

# Bestie photo (local file name or online URL)
photo_url = "https://i.ibb.co/3h6vY6x/bestie.jpg"  # Replace with your photo URL

# Background music (online mp3 or local path)
music_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"  # Replace if you want
# ===============================
# DO NOT TOUCH BELOW
# ===============================

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Happy Birthday {{BESTIE_NAME}}</title>
<style>
body{
    margin:0;
    padding:0;
    overflow:hidden;
    height:100vh;
    font-family:'Comic Sans MS','Segoe UI',sans-serif;
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    color:white;
}

/* Center card styling */
.center-card{
    position:absolute;
    top:50%;
    left:50%;
    transform:translate(-50%,-50%);
    background: rgba(255,255,255,0.08);
    border-radius:25px;
    padding: 40px 50px;
    text-align:center;
    width:90%;
    max-width:450px;
    box-shadow: 0 0 50px rgba(255,105,180,0.5);
    backdrop-filter: blur(10px);
    animation: pop 1.2s ease;
}

.center-card img{
    width:120px;
    height:120px;
    border-radius:50%;
    object-fit:cover;
    margin-bottom:20px;
    border:3px solid #ff77aa;
}

@keyframes pop{
    from{transform:translate(-50%,-50%) scale(0.5);opacity:0;}
    to{transform:translate(-50%,-50%) scale(1);opacity:1;}
}

.center-card h1{
    font-size:2.8em;
    margin-bottom:10px;
    color:#ff77aa;
    text-shadow:0 0 25px hotpink;
}

.message-box{
    margin-top:20px;
    font-size:1.2em;
    line-height:1.8em;
    height:140px;
    overflow:hidden;
    position:relative;
}

/* Scroll animation for messages */
.scroll-message{
    position:absolute;
    width:100%;
    animation: scrollUp 15s linear infinite;
}

@keyframes scrollUp{
    0%{top:100%;}
    100%{top:-100%;}
}

/* Hearts & Roses */
.heart, .rose{
    position:absolute;
    pointer-events:none;
    font-size:20px;
    animation: floatUp 6s linear infinite;
}

@keyframes floatUp{
    from{transform:translateY(100vh); opacity:1;}
    to{transform:translateY(-10vh); opacity:0;}
}

/* Background names */
.bg-name{
    position:absolute;
    font-size:35px;
    color:rgba(255,255,255,0.08);
    white-space:nowrap;
    animation: moveSide 20s linear infinite;
}

@keyframes moveSide{
    from{left:-200px;}
    to{left:100vw;}
}

/* Fireworks sparks */
.spark{
    position:absolute;
    width:6px;
    height:6px;
    background:yellow;
    border-radius:50%;
    animation:spark 1.2s linear infinite;
}

@keyframes spark{
    from{opacity:1;transform:scale(1);}
    to{opacity:0;transform:scale(2);}
}
</style>
</head>
<body>

<!-- Background music -->
<audio autoplay loop>
  <source src="{{MUSIC_URL}}" type="audio/mpeg">
</audio>

<!-- Center card -->
<div class="center-card">
<img src="{{PHOTO_URL}}" alt="Bestie Photo">
<h1>🎂 Happy Birthday 🎂</h1>
<h2>💖 {{BESTIE_NAME}} 💖</h2>
<div class="message-box">
    <div class="scroll-message">
        {{MESSAGES}}
    </div>
</div>
</div>

<script>
// Hearts and Roses
function createElement(className, inner){
    let el=document.createElement("div");
    el.className=className;
    el.innerHTML=inner;
    el.style.left=Math.random()*100+"vw";
    el.style.fontSize=(Math.random()*25+15)+"px";
    document.body.appendChild(el);
    setTimeout(()=>el.remove(),6000);
}

// Intervals
setInterval(()=>{ createElement("heart","❤️"); }, 300);
setInterval(()=>{ createElement("rose","🌹"); }, 700);

// Background names
let bgNames = {{BG_NAMES}};
setInterval(()=>{
    let n=document.createElement("div");
    n.className="bg-name";
    n.innerHTML=bgNames[Math.floor(Math.random()*bgNames.length)];
    n.style.top=Math.random()*100+"vh";
    document.body.appendChild(n);
    setTimeout(()=>n.remove(),20000);
},900);

// Fireworks sparks
setInterval(()=>{
    let s=document.createElement("div");
    s.className="spark";
    s.style.left=Math.random()*100+"vw";
    s.style.top=Math.random()*100+"vh";
    document.body.appendChild(s);
    setTimeout(()=>s.remove(),1200);
},150);
</script>

</body>
</html>
"""

# Prepare messages
msg_html = "<br>".join(messages)

# Replace placeholders
html_final = html_template.replace("{{BESTIE_NAME}}", bestie_name)
html_final = html_final.replace("{{MESSAGES}}", msg_html)
html_final = html_final.replace("{{BG_NAMES}}", str(background_names))
html_final = html_final.replace("{{PHOTO_URL}}", photo_url)
html_final = html_final.replace("{{MUSIC_URL}}", music_url)

# Save HTML file
with open("index.html","w",encoding="utf-8") as f:
    f.write(html_final)

print("🔥 Ultimate Pro birthday card ready: index.html")
print("▶️ Double-click to open or upload to GitHub Pages")


# ===============================
# CUSTOMIZE ONLY THIS PART
# ===============================

bestie_name = "Your Bestie"

# Scroll messages
messages = [
    "💖 You are the most special person in my life 💖",
    "😊 Always keep smiling and shining 😊",
    "🌸 Every moment with you is unforgettable 🌸",
    "🎂 Happy Birthday to the most amazing bestie 🎂",
    "🎉 May all your dreams come true 🎉"
]

# Background names
background_names = ["Bestie","Friend","Buddy","Partner-in-crime","Pal"]

# Bestie photo (URL)
photo_url = "https://i.ibb.co/3h6vY6x/bestie.jpg"

# Background music
music_url = "https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3"

# Cake images (left and right)
cake_left = "https://i.ibb.co/f0k3J0B/cake-left.png"
cake_right = "https://i.ibb.co/M8ZkB0F/cake-right.png"

# ===============================
# DO NOT TOUCH BELOW
# ===============================

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Happy Birthday {{BESTIE_NAME}}</title>
<style>
body{
    margin:0;
    padding:0;
    overflow:hidden;
    height:100vh;
    font-family:'Comic Sans MS','Segoe UI',sans-serif;
    background: linear-gradient(135deg, #1e3c72, #2a5298);
    color:white;
}

/* Center card */
.center-card{
    position:absolute;
    top:50%;
    left:50%;
    transform:translate(-50%,-50%);
    background: rgba(255,255,255,0.08);
    border-radius:25px;
    padding: 40px 50px;
    text-align:center;
    width:90%;
    max-width:480px;
    box-shadow: 0 0 60px rgba(255,105,180,0.5);
    backdrop-filter: blur(12px);
    animation: pop 1.2s ease;
}

.center-card img{
    width:120px;
    height:120px;
    border-radius:50%;
    object-fit:cover;
    margin-bottom:20px;
    border:3px solid #ff77aa;
}

@keyframes pop{
    from{transform:translate(-50%,-50%) scale(0.5);opacity:0;}
    to{transform:translate(-50%,-50%) scale(1);opacity:1;}
}

.center-card h1{
    font-size:2.8em;
    margin-bottom:10px;
    color:#ff77aa;
    text-shadow:0 0 25px hotpink;
}

.message-box{
    margin-top:20px;
    font-size:1.2em;
    line-height:1.8em;
    height:140px;
    overflow:hidden;
    position:relative;
}

.scroll-message{
    position:absolute;
    width:100%;
    animation: scrollUp 15s linear infinite;
}

@keyframes scrollUp{
    0%{top:100%;}
    100%{top:-100%;}
}

/* Background hearts, roses */
.heart, .rose{
    position:absolute;
    pointer-events:none;
    font-size:20px;
    animation: floatUp 6s linear infinite;
}

@keyframes floatUp{
    from{transform:translateY(100vh); opacity:1;}
    to{transform:translateY(-10vh); opacity:0;}
}

/* Background names */
.bg-name{
    position:absolute;
    font-size:35px;
    color:rgba(255,255,255,0.08);
    white-space:nowrap;
    animation: moveSide 20s linear infinite;
}

@keyframes moveSide{
    from{left:-200px;}
    to{left:100vw;}
}

/* Sparks / fireworks */
.spark{
    position:absolute;
    width:6px;
    height:6px;
    background:yellow;
    border-radius:50%;
    animation:spark 1.2s linear infinite;
}

@keyframes spark{
    from{opacity:1;transform:scale(1);}
    to{opacity:0;transform:scale(2);}
}

/* Cake images */
.cake{
    position:absolute;
    bottom:20px;
    width:120px;
}

#cake-left{left:20px;}
#cake-right{right:20px;}

/* Candle flames */
.flame{
    position:absolute;
    font-size:18px;
    animation: flicker 0.3s infinite alternate;
}

@keyframes flicker{
    0%{opacity:1; transform:translateY(0);}
    100%{opacity:0.6; transform:translateY(-2px);}
}
</style>
</head>
<body>

<!-- Music -->
<audio autoplay loop>
  <source src="{{MUSIC_URL}}" type="audio/mpeg">
</audio>

<!-- Cakes with candles -->
<img id="cake-left" class="cake" src="{{CAKE_LEFT}}">
<img id="cake-right" class="cake" src="{{CAKE_RIGHT}}">
<div class="flame" style="left:55px;bottom:140px;">🔥</div>
<div class="flame" style="left:415px;bottom:140px;">🔥</div>

<!-- Center card -->
<div class="center-card">
<img src="{{PHOTO_URL}}" alt="Bestie Photo">
<h1>🎂 Happy Birthday 🎂</h1>
<h2>💖 {{BESTIE_NAME}} 💖</h2>
<div class="message-box">
    <div class="scroll-message">
        {{MESSAGES}}
    </div>
</div>
</div>

<script>
// Floating hearts and roses
function createElement(className, inner){
    let el=document.createElement("div");
    el.className=className;
    el.innerHTML=inner;
    el.style.left=Math.random()*100+"vw";
    el.style.fontSize=(Math.random()*25+15)+"px";
    document.body.appendChild(el);
    setTimeout(()=>el.remove(),6000);
}

// Intervals
setInterval(()=>{ createElement("heart","❤️"); }, 300);
setInterval(()=>{ createElement("rose","🌹"); }, 700);

// Background names
let bgNames = {{BG_NAMES}};
setInterval(()=>{
    let n=document.createElement("div");
    n.className="bg-name";
    n.innerHTML=bgNames[Math.floor(Math.random()*bgNames.length)];
    n.style.top=Math.random()*100+"vh";
    document.body.appendChild(n);
    setTimeout(()=>n.remove(),20000);
},900);

// Fireworks sparks
setInterval(()=>{
    let s=document.createElement("div");
    s.className="spark";
    s.style.left=Math.random()*100+"vw";
    s.style.top=Math.random()*100+"vh";
    document.body.appendChild(s);
    setTimeout(()=>s.remove(),1200);
},150);

</script>

</body>
</html>
"""

# Prepare messages HTML
msg_html = "<br>".join(messages)

# Replace placeholders
html_final = html_template.replace("{{BESTIE_NAME}}", bestie_name)
html_final = html_final.replace("{{MESSAGES}}", msg_html)
html_final = html_final.replace("{{BG_NAMES}}", str(background_names))
html_final = html_final.replace("{{PHOTO_URL}}", photo_url)
html_final = html_final.replace("{{MUSIC_URL}}", music_url)
html_final = html_final.replace("{{CAKE_LEFT}}", cake_left)
html_final = html_final.replace("{{CAKE_RIGHT}}", cake_right)

# Write to HTML file
with open("index.html","w",encoding="utf-8") as f:
    f.write(html_final)

print("🎉 Ultimate Premium Birthday Card ready: index.html")
print("▶️ Double-click to open or upload to GitHub Pages")# ===============================
# CUSTOMIZE ONLY THIS PART
# ===============================

bestie_name = "Your Bestie"  # Center card name

# Scroll messages (customizable)
messages = [
    "💖 You are my most special person 💖",
    "🌸 Every moment with you is unforgettable 🌸",
    "😊 Always keep smiling 😊",
    "🎂 Happy Birthday! 🎂",
    "🎉 May all your dreams come true 🎉"
]

# Background names floating (customizable)
background_names = ["Bestie","Friend","Buddy","Partner-in-crime","Pal"]

# ===============================
# DO NOT TOUCH BELOW
# ===============================

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Happy Birthday {{BESTIE_NAME}}</title>
<style>
body{
    margin:0;
    padding:0;
    overflow:hidden;
    height:100vh;
    font-family:'Segoe UI','Comic Sans MS',sans-serif;
    background: #6a0dad; /* Purple background */
    color:white;
}

/* Center card 3D style */
.center-card{
    position:absolute;
    top:50%;
    left:50%;
    transform:translate(-50%,-50%);
    background: rgba(255,255,255,0.05);
    border-radius:25px;
    padding:50px 60px;
    text-align:center;
    width:90%;
    max-width:480px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.5), 0 0 20px #ff77aa inset;
    backdrop-filter: blur(8px);
    perspective:1000px;
    animation: pop 1.2s ease;
}

.center-card h1{
    font-size:2.8em;
    color:#ff77aa;
    text-shadow:0 0 25px #ff1493;
    margin-bottom:15px;
}

.center-card h2{
    font-size:2em;
    color:#fff;
    margin-bottom:15px;
}

.message-box{
    margin-top:20px;
    font-size:1.2em;
    line-height:1.8em;
    height:140px;
    overflow:hidden;
    position:relative;
}

.scroll-message{
    position:absolute;
    width:100%;
    animation: scrollUp 15s linear infinite;
}

@keyframes pop{
    from{transform:translate(-50%,-50%) rotateX(20deg) scale(0.6); opacity:0;}
    to{transform:translate(-50%,-50%) rotateX(0deg) scale(1); opacity:1;}
}

@keyframes scrollUp{
    0%{top:100%;}
    100%{top:-100%;}
}

/* Floating hearts, roses, I❤️You */
.floating{
    position:absolute;
    pointer-events:none;
    font-size:18px;
    animation: floatUp 6s linear infinite;
}

@keyframes floatUp{
    from{transform:translateY(100vh); opacity:1;}
    to{transform:translateY(-10vh); opacity:0;}
}

/* Background names */
.bg-name{
    position:absolute;
    font-size:35px;
    color:rgba(255,255,255,0.08);
    white-space:nowrap;
    animation: moveSide 20s linear infinite;
}

@keyframes moveSide{
    from{left:-200px;}
    to{left:100vw;}
}

/* Cake */
.cake{
    position:absolute;
    bottom:20px;
    left:20px;
    width:120px;
}

/* Candle flame */
.flame{
    position:absolute;
    font-size:20px;
    animation: flicker 0.3s infinite alternate;
}

@keyframes flicker{
    0%{opacity:1; transform:translateY(0);}
    100%{opacity:0.6; transform:translateY(-2px);}
}
</style>
</head>
<body>

<!-- Single Cake -->
<div class="cake">🎂</div>
<div class="flame" style="left:55px;bottom:140px;">🔥</div>

<!-- Center card -->
<div class="center-card">
<h1>🎉 Happy Birthday 🎉</h1>
<h2>💖 {{BESTIE_NAME}} 💖</h2>
<div class="message-box">
    <div class="scroll-message">
        {{MESSAGES}}
    </div>
</div>
</div>

<script>
// Floating elements
function createFloating(inner){
    let el=document.createElement("div");
    el.className="floating";
    el.innerHTML=inner;
    el.style.left=Math.random()*100+"vw";
    el.style.fontSize=(Math.random()*20+10)+"px";
    document.body.appendChild(el);
    setTimeout(()=>el.remove(),6000);
}

// Hearts + Roses + I❤️You
setInterval(()=>{ createFloating("❤️"); },300);
setInterval(()=>{ createFloating("🌹"); },700);
setInterval(()=>{ createFloating("I❤️You"); },900);

// Background names
let bgNames = {{BG_NAMES}};
setInterval(()=>{
    let n=document.createElement("div");
    n.className="bg-name";
    n.innerHTML=bgNames[Math.floor(Math.random()*bgNames.length)];
    n.style.top=Math.random()*100+"vh";
    document.body.appendChild(n);
    setTimeout(()=>n.remove(),20000);
},900);

</script>

</body>
</html>
"""

# Prepare messages HTML
msg_html = "<br>".join(messages)

# Replace placeholders
html_final = html_template.replace("{{BESTIE_NAME}}", bestie_name)
html_final = html_final.replace("{{MESSAGES}}", msg_html)
html_final = html_final.replace("{{BG_NAMES}}", str(background_names))

# Save HTML file
with open("index.html","w",encoding="utf-8") as f:
    f.write(html_final)

print("💜 Ultimate Purple Pro Birthday Card ready: index.html")
print("▶️ Double-click to view or upload to GitHub Pages")


# ===============================
# CUSTOMIZE ONLY THIS PART
# ===============================

bestie_name = "Your Bestie"

# Scroll messages
messages = [
    "💖 You are my most special person 💖",
    "🌸 Every moment with you is unforgettable 🌸",
    "😊 Always keep smiling 😊",
    "🎂 Happy Birthday! 🎂",
    "🎉 May all your dreams come true 🎉"
]

# Background names
background_names = ["Bestie","Friend","Buddy","Partner-in-crime","Pal"]

# ===============================
# DO NOT TOUCH BELOW
# ===============================

html_template = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Happy Birthday {{BESTIE_NAME}}</title>
<style>
body{
    margin:0; padding:0; overflow:hidden; height:100vh;
    font-family:'Segoe UI','Comic Sans MS',sans-serif;
    background: linear-gradient(135deg,#4b006e,#6a0dad,#8a2be2);
    color:white;
}

/* Center card */
.center-card{
    position:absolute; top:50%; left:50%;
    transform:translate(-50%,-50%);
    background: rgba(255,255,255,0.05);
    border-radius:30px;
    padding:50px 60px;
    text-align:center;
    width:90%; max-width:500px;
    box-shadow: 0 0 60px rgba(255,0,255,0.4), 0 0 20px inset rgba(0,255,255,0.2);
    backdrop-filter: blur(12px);
    animation: pop 1.2s ease;
    position:relative;
}

/* Rotating corners */
.corner{
    position:absolute;
    width:30px; height:30px;
    border:4px solid #ff00ff;
    border-radius:50%;
    top:0; left:0;
    animation: rotateCorner 4s linear infinite;
}
.corner.top-right{top:0; right:0; left:auto;}
.corner.bottom-left{bottom:0; left:0; top:auto;}
.corner.bottom-right{bottom:0; right:0; top:auto; left:auto;}

@keyframes rotateCorner{
    0%{transform:rotate(0deg);}
    100%{transform:rotate(360deg);}
}

/* Headings normal style but stylish readable */
.center-card h1{
    font-size:2.8em; color:#ff77aa;
    text-shadow:0 0 20px #ff1493;
    margin-bottom:15px;
    font-weight:normal;
}

.center-card h2{
    font-size:2em; color:#fff;
    margin-bottom:15px; font-weight:normal;
}

.message-box{
    margin-top:20px;
    font-size:1.2em;
    line-height:1.8em;
    height:150px;
    overflow:hidden;
    position:relative;
}

.scroll-message{
    position:absolute;
    width:100%;
    animation: scrollUp 15s linear infinite;
}

@keyframes pop{
    from{transform:translate(-50%,-50%) scale(0.6); opacity:0;}
    to{transform:translate(-50%,-50%) scale(1); opacity:1;}
}

@keyframes scrollUp{
    0%{top:100%;}
    100%{top:-100%;}
}

/* Floating elements */
.floating{
    position:absolute;
    pointer-events:none;
    font-size:18px;
    animation: floatUp 6s linear infinite;
}

@keyframes floatUp{
    from{transform:translateY(100vh); opacity:1;}
    to{transform:translateY(-10vh); opacity:0;}
}

/* Background names */
.bg-name{
    position:absolute;
    font-size:35px;
    color:rgba(255,255,255,0.08);
    white-space:nowrap;
    animation: moveSide 20s linear infinite;
}

@keyframes moveSide{
    from{left:-200px;}
    to{left:100vw;}
}

/* Cake */
.cake{
    position:absolute; bottom:20px; left:20px; font-size:60px;
}

/* Candle flame */
.flame{
    position:absolute; font-size:24px;
    animation: flicker 0.3s infinite alternate;
}
@keyframes flicker{
    0%{opacity:1; transform:translateY(0);}
    100%{opacity:0.6; transform:translateY(-2px);}
}

/* Sparks / particles */
.spark{
    position:absolute;
    width:6px; height:6px;
    background:yellow;
    border-radius:50%;
    animation:spark 1.2s linear infinite;
}
@keyframes spark{
    from{opacity:1; transform:scale(1);}
    to{opacity:0; transform:scale(2);}
}
</style>
</head>
<body>

<!-- Cake + candle -->
<div class="cake">🎂</div>
<div class="flame" style="left:55px;bottom:140px;">🔥</div>

<!-- Center card -->
<div class="center-card">
<div class="corner top-left"></div>
<div class="corner top-right"></div>
<div class="corner bottom-left"></div>
<div class="corner bottom-right"></div>
<h1>🎉 Happy Birthday 🎉</h1>
<h2>💖 {{BESTIE_NAME}} 💖</h2>
<div class="message-box">
    <div class="scroll-message">{{MESSAGES}}</div>
</div>
</div>

<script>
// Floating emojis
function createFloating(inner){
    let el=document.createElement("div");
    el.className="floating";
    el.innerHTML=inner;
    el.style.left=Math.random()*100+"vw";
    el.style.fontSize=(Math.random()*20+10)+"px";
    document.body.appendChild(el);
    setTimeout(()=>el.remove(),6000);
}

// Hearts, Roses, I❤️You
setInterval(()=>{ createFloating("❤️"); },300);
setInterval(()=>{ createFloating("🌹"); },700);
setInterval(()=>{ createFloating("I❤️You"); },900);

// Background names
let bgNames = {{BG_NAMES}};
setInterval(()=>{
    let n=document.createElement("div");
    n.className="bg-name";
    n.innerHTML=bgNames[Math.floor(Math.random()*bgNames.length)];
    n.style.top=Math.random()*100+"vh";
    document.body.appendChild(n);
    setTimeout(()=>n.remove(),20000);
},900);

// Sparks / particles
setInterval(()=>{
    let s=document.createElement("div");
    s.className="spark";
    s.style.left=Math.random()*100+"vw";
    s.style.top=Math.random()*100+"vh";
    document.body.appendChild(s);
    setTimeout(()=>s.remove(),1200);
},150);
</script>
</body>
</html>
"""

# Prepare messages
msg_html = "<br>".join(messages)

# Replace placeholders
html_final = html_template.replace("{{BESTIE_NAME}}", bestie_name)
html_final = html_final.replace("{{MESSAGES}}", msg_html)
html_final = html_final.replace("{{BG_NAMES}}", str(background_names))

# Save HTML
with open("index.html","w",encoding="utf-8") as f:
    f.write(html_final)

print("💜 Ultimate Futuristic Birthday Card with rotating corners ready: index.html")
print("▶️ Double-click to open or upload to GitHub Pages")