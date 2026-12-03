<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FaceMark – Attendance that marks itself</title>

<style>
:root {
    --bg: #1A0B2E;
    --surf: #271445;
    --ink: #F4EEFF;
    --mut: #B7A7D6;
    --line: #3d2663;
    --lime: #B8FF3C;
    --no: #FF7A95;
    --nobg: #4a1c3a;
    --okbg: #2c4a14;
    color-scheme: dark;
}

html {
    scroll-behavior: smooth;
    scroll-padding-top: 70px;
}

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    background: var(--bg);
    color: var(--ink);
    font: 400 16px/1.55 system-ui, "Segoe UI", sans-serif;
}

.w {
    max-width: 1040px;
    margin: 0 auto;
    padding: 0 18px;
}

nav.top {
    position: sticky;
    top: 0;
    z-index: 20;
    border-bottom: 1px solid transparent;
    transition: background .3s, border-color .3s;
}

nav.top.s {
    background: rgba(26,11,46,.82);
    backdrop-filter: blur(12px);
    border-color: var(--line);
}

nav.top .w {
    display: flex;
    align-items: center;
    justify-content: space-between;
    height: 60px;
}

.logo {
    font-weight: 800;
    font-size: 20px;
    color: var(--ink);
    text-decoration: none;
}

.logo b {
    color: var(--lime);
}

a:focus-visible,
button:focus-visible,
input:focus-visible {
    outline: 3px solid var(--lime);
    outline-offset: 3px;
}

.btn {
    display: inline-block;
    background: var(--lime);
    color: #1A0B2E;
    border: 2px solid var(--lime);
    border-radius: 10px;
    padding: 11px 18px;
    font: 800 15px inherit;
    font-family: inherit;
    text-decoration: none;
    cursor: pointer;
    transition: transform .25s, box-shadow .25s;
}

.btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 22px rgba(184,255,60,.25);
}

.btn.o {
    background: transparent;
    color: var(--ink);
    border-color: var(--line);
}

.btn.o:hover {
    border-color: var(--lime);
    box-shadow: none;
}

.btn.sm {
    padding: 7px 12px;
    font-size: 13px;
}

.btn:disabled {
    opacity: .45;
    cursor: not-allowed;
    transform: none;
    box-shadow: none;
}

.hero {
    padding: 52px 0 40px;
    max-width: 680px;
}

h1 {
    font-size: clamp(38px,6vw,62px);
    line-height: 1.02;
    letter-spacing: -.03em;
    font-weight: 800;
    margin: 0 0 16px;
}

.hero p {
    color: var(--mut);
    font-size: 18px;
    margin: 0 0 24px;
}

.cta {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
}

.steps {
    display: grid;
    grid-template-columns: repeat(3,1fr);
    gap: 14px;
    margin: 36px 0;
}

.card {
    background: var(--surf);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 18px;
}

.card b {
    display: block;
    color: var(--lime);
    font-size: 26px;
}

.card h3 {
    margin: 0 0 4px;
    font-size: 17px;
}

.card p {
    margin: 0;
    color: var(--mut);
    font-size: 15px;
}

.stats {
    display: grid;
    grid-template-columns: repeat(4,1fr);
    gap: 12px;
    margin: 8px 0 28px;
}

.stat {
    background: var(--surf);
    border: 1px solid var(--line);
    border-radius: 12px;
    padding: 14px;
}

.stat b {
    display: block;
    font-size: 30px;
    font-weight: 800;
    color: var(--lime);
    line-height: 1.1;
}

.stat span {
    color: var(--mut);
    font-size: 14px;
}

h2 {
    font-size: clamp(26px,4vw,36px);
    letter-spacing: -.02em;
    margin: 0 0 18px;
}

.tabs {
    display: flex;
    gap: 4px;
    border-bottom: 1px solid var(--line);
    margin-bottom: 16px;
    overflow-x: auto;
}

.tabs button {
    background: none;
    border: 0;
    border-bottom: 3px solid transparent;
    padding: 10px 14px;
    font: 700 15px inherit;
    font-family: inherit;
    color: var(--mut);
    cursor: pointer;
    white-space: nowrap;
}

.tabs button[aria-selected="true"] {
    color: var(--lime);
    border-color: var(--lime);
}

.ag {
    display: grid;
    grid-template-columns: 1.5fr 1fr;
    gap: 16px;
}

.pn {
    background: var(--surf);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 16px;
}

.pn h3 {
    margin: 0 0 10px;
}

.cam {
    position: relative;
    aspect-ratio: 4/3;
    background: #0d0517;
    border-radius: 10px;
    overflow: hidden;
    display: grid;
    place-items: center;
    color: var(--mut);
    text-align: center;
    padding: 12px;
}

.cam video {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
}

.bxs {
    position: absolute;
    inset: 0;
    pointer-events: none;
}

.bx {
    position: absolute;
    border: 3px solid var(--lime);
    border-radius: 10px;
}

.bx.u {
    border-color: var(--no);
}

.bx i {
    position: absolute;
    left: -3px;
    top: -31px;
    background: var(--lime);
    color: #1A0B2E;
    font: 800 12px/1 inherit;
    font-family: inherit;
    font-style: normal;
    padding: 7px 9px;
    border-radius: 6px;
    white-space: nowrap;
}

.bx.u i {
    background: var(--no);
}

.row {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 12px;
    align-items: center;
}

.note {
    color: var(--mut);
    font-size: 13px;
    margin: 10px 0 0;
}

ul.log {
    list-style: none;
    margin: 0;
    padding: 0;
    max-height: 330px;
    overflow: auto;
}

ul.log li {
    display: flex;
    justify-content: space-between;
    gap: 8px;
    padding: 9px 0;
    border-bottom: 1px solid var(--line);
}

.tag {
    font-size: 12px;
    font-weight: 700;
    padding: 3px 10px;
    border-radius: 99px;
    white-space: nowrap;
    align-self: center;
}

.tag.p {
    background: var(--okbg);
    color: var(--lime);
}

.tag.a {
    background: var(--nobg);
    color: var(--no);
}

.empty {
    color: var(--mut);
    padding: 12px 0;
}

input {
    font: inherit;
    font-family: inherit;
    color: var(--ink);
    background: var(--bg);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 10px 12px;
    min-width: 0;
}

select {
    font: inherit;
    color: var(--ink);
    background: var(--bg);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 10px 12px;
}

.form {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-bottom: 12px;
}

.form input {
    flex: 1 1 150px;
}

.thumbs {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    margin-top: 10px;
}

.thumbs img {
    width: 54px;
    height: 54px;
    object-fit: cover;
    border-radius: 8px;
    border: 2px solid var(--lime);
}

.sc {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    min-width: 480px;
}

th, td {
    text-align: left;
    padding: 10px 8px;
    border-bottom: 1px solid var(--line);
}

th {
    color: var(--mut);
    font-size: 13px;
}

#toast {
    position: fixed;
    left: 50%;
    bottom: 24px;
    transform: translateX(-50%) translateY(20px);
    background: var(--lime);
    color: #1A0B2E;
    font-weight: 800;
    padding: 12px 18px;
    border-radius: 10px;
    opacity: 0;
    transition: .3s;
    z-index: 50;
    max-width: 90vw;
    text-align: center;
}

#toast.show {
    opacity: 1;
    transform: translateX(-50%);
}

#toast.err {
    background: var(--no);
}

footer {
    padding: 28px 0;
    color: var(--mut);
    font-size: 14px;
    border-top: 1px solid var(--line);
    margin-top: 48px;
}

[hidden] {
    display: none !important;
}

@media(max-width:760px) {
    .ag, .steps {
        grid-template-columns: 1fr;
    }

    .stats {
        grid-template-columns: repeat(2,1fr);
    }
}

@media(prefers-reduced-motion:reduce) {
    html {
        scroll-behavior: auto;
    }

    * {
        transition: none !important;
    }
}
</style>
</head>

<body>

<nav class="top" id="nav">
    <div class="w">
        <a class="logo" href="#top">Face<b>Mark</b></a>
        <a href="#app" class="btn sm">Open app</a>
    </div>
</nav>

<main id="top" class="w">

<div class="hero">
    <h1>Attendance that marks itself.</h1>
    <p>Point the camera at the class. FaceMark recognises each student and records who is present, with no roll calls and no paper registers.</p>
    <div class="cta">
        <a class="btn" href="#app">Start taking attendance</a>
        <a class="btn o" href="#how">How it works</a>
    </div>
</div>

<div class="steps" id="how">
    <div class="card">
        <b>1</b>
        <h3>Enrol a face</h3>
        <p>Capture a few photos of each student.</p>
    </div>
    <div class="card">
        <b>2</b>
        <h3>Scan with the camera</h3>
        <p>Faces are matched in real time.</p>
    </div>
    <div class="card">
        <b>3</b>
        <h3>Attendance is saved</h3>
        <p>Stored with date, time and match score.</p>
    </div>
</div>

<section id="app">

<h2>Attendance dashboard</h2>

<div class="stats">
    <div class="stat"><b id="sT">–</b><span>Students enrolled</span></div>
    <div class="stat"><b id="sP">–</b><span>Present today</span></div>
    <div class="stat"><b id="sA">–</b><span>Absent today</span></div>
    <div class="stat"><b id="sR">–</b><span>Attendance rate</span></div>
</div>

<div class="tabs" role="tablist">
    <button role="tab" aria-selected="true" data-t="live">Take attendance</button>
    <button role="tab" aria-selected="false" data-t="stu">Students</button>
    <button role="tab" aria-selected="false" data-t="rep">Report</button>
</div>

<div id="live" class="ag">

    <div class="pn">
        <h3>Live camera</h3>
        <div class="cam">
            <span id="msgL">Camera is off.<br>Start it to begin scanning.</span>
            <video id="vidL" autoplay playsinline muted hidden></video>
            <div class="bxs" id="bxs"></div>
        </div>
        <div class="row">
            <button class="btn" id="startL">Start scanning</button>
            <span class="note" id="stL" style="margin:0"></span>
        </div>
        <p class="note">Each frame is sent to your Python server, matched against enrolled faces and saved to the database.</p>
    </div>

    <div class="pn">
        <h3>Present today</h3>
        <ul class="log" id="log"></ul>
    </div>

</div>

<div id="stu" hidden>

    <div class="pn">
        <h3>Enrol a student</h3>
        <div class="form">
            <input id="nm" placeholder="Full name" aria-label="Full name">
            <input id="rl" placeholder="Roll number" aria-label="Roll number">
        </div>

        <div class="cam" style="max-width:420px">
            <span id="msgS">Start the camera, then capture 3–8 photos.</span>
            <video id="vidS" autoplay playsinline muted hidden></video>
        </div>

        <div class="row">
            <button class="btn o" id="startS">Start camera</button>
            <button class="btn" id="snap" disabled>Capture photo</button>
            <button class="btn" id="save" disabled>Save student</button>
        </div>

        <div class="thumbs" id="thumbs"></div>
        <p class="note" id="cnt">0 photos captured. Face the camera in good light and turn your head slightly between photos.</p>
    </div>

    <div class="pn" style="margin-top:16px">
        <h3>Enrolled students</h3>
        <div class="sc">
            <table>
                <thead>
                    <tr><th>Name</th><th>Roll no.</th><th>Today</th><th></th></tr>
                </thead>
                <tbody id="stuB"></tbody>
            </table>
        </div>
    </div>

</div>

<div id="rep" hidden>
    <div class="pn">
        <h3>Attendance report</h3>

        <div class="form">
            <input type="date" id="dt" aria-label="Date">
            <input id="q" placeholder="Search name or roll number" aria-label="Search">
            <select id="f" aria-label="Filter">
                <option value="all">All</option>
                <option value="p">Present</option>
                <option value="a">Absent</option>
            </select>
            <a class="btn o" id="exp" href="/api/export">Download CSV</a>
        </div>

        <div class="sc">
            <table>
                <thead>
                    <tr><th>Name</th><th>Roll no.</th><th>Status</th><th>Time</th><th>Match</th></tr>
                </thead>
                <tbody id="repB"></tbody>
            </table>
        </div>
    </div>
</div>

</section>
</main>

<footer>
    <div class="w">FaceMark · Python, OpenCV, face_recognition, SQLite, Flask</div>
</footer>

<div id="toast" role="status"></div>

<script>
var $ = function(i) {
    return document.getElementById(i);
};

var esc = function(s) {
    return String(s).replace(/[&<>"]/g, function(c) {
        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;"
        }[c];
    });
};

var tag = function(p) {
    return '<span class="tag ' + (p ? 'p' : 'a') + '">' +
        (p ? 'Present' : 'Absent') + '</span>';
};

var stream = null;
var scanTimer = null;
var busy = false;
var shots = [];
var tt = null;
var mode = null;

function toast(m, err) {
    var t = $("toast");
    t.textContent = m;
    t.className = "show" + (err ? " err" : "");
    clearTimeout(tt);
    tt = setTimeout(function() {
        t.className = "";
    }, 3200);
}

function api(path, opt) {
    return fetch(path, opt).then(function(r) {
        return r.json().then(function(j) {
            if (!r.ok) throw new Error(j.error || "Request failed");
            return j;
        });
    });
}

function post(path, body) {
    return api(path, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(body)
    });
}

/* Camera functions */

function camOff() {
    clearInterval(scanTimer);
    scanTimer = null;

    if (stream) {
        stream.getTracks().forEach(function(t) {
            t.stop();
        });
        stream = null;
    }

    ["L", "S"].forEach(function(k) {
        $("vid" + k).hidden = true;
        $("msg" + k).hidden = false;
    });

    $("startL").textContent = "Start scanning";
    $("startS").textContent = "Start camera";
    $("snap").disabled = true;
    $("bxs").innerHTML = "";
    $("stL").textContent = "";
    mode = null;
}

function camOn(k) {
    camOff();

    if (!navigator.mediaDevices ||
        !navigator.mediaDevices.getUserMedia) {
        toast("Open this page at http://localhost:5000 to use the camera.", true);
        return Promise.resolve(false);
    }

    return navigator.mediaDevices.getUserMedia({
        video: {width: 640, height: 480}
    }).then(function(s) {
        stream = s;
        var v = $("vid" + k);
        v.srcObject = s;
        v.hidden = false;
        $("msg" + k).hidden = true;
        mode = k;
        return true;
    }).catch(function() {
        toast("Camera blocked or unavailable. Allow camera access and close other apps using it.", true);
        return false;
    });
}

function grab(v, w) {
    var c = document.createElement("canvas");
    c.width = w;
    c.height = Math.round(w * v.videoHeight / v.videoWidth) || Math.round(w * .75);
    c.getContext("2d").drawImage(v, 0, 0, c.width, c.height);
    return c.toDataURL("image/jpeg", .8);
}

/* Live attendance */

$("startL").onclick = function() {
    if (mode === "L") {
        camOff();
        return;
    }

    camOn("L").then(function(ok) {
        if (!ok) return;

        $("startL").textContent = "Stop scanning";
        $("stL").textContent = "Scanning…";
        scanTimer = setInterval(scan, 1300);
    });
};

function scan() {
    var v = $("vidL");

    if (busy || !v.videoWidth) return;

    busy = true;

    post("/api/recognize", {image: grab(v, 480)})
        .then(function(r) {
            var h = "";

            r.faces.forEach(function(f) {
                var b = f.box;

                h += '<div class="bx' +
                    (f.known ? '' : ' u') +
                    '" style="left:' + b.left * 100 +
                    '%;top:' + b.top * 100 +
                    '%;width:' + (b.right - b.left) * 100 +
                    '%;height:' + (b.bottom - b.top) * 100 +
                    '%"><i>' + esc(f.name) +
                    (f.known ? ' · ' + f.confidence + '%' : '') +
                    '</i></div>';

                if (f.new) toast("Marked present: " + f.name);
            });

            $("bxs").innerHTML = h;

            if (r.faces.some(function(f) {
                return f.new;
            })) {
                refresh();
            }
        })
        .catch(function(e) {
            $("stL").textContent = "Server error";
            console.error(e);
        })
        .then(function() {
            busy = false;
            if (mode === "L") $("stL").textContent = "Scanning…";
        });
}

/* Student enrolment */

function upd() {
    var n = shots.length;

    $("cnt").textContent = n + " photo" +
        (n === 1 ? "" : "s") +
        " captured" +
        (n < 3 ? " (need at least 3)" : "") + ".";

    $("save").disabled = n < 3;

    $("thumbs").innerHTML = shots.map(function(s) {
        return '<img alt="Captured face" src="' + s + '">';
    }).join("");
}

$("startS").onclick = function() {
    if (mode === "S") {
        camOff();
        return;
    }

    camOn("S").then(function(ok) {
        if (ok) {
            $("startS").textContent = "Stop camera";
            $("snap").disabled = false;
        }
    });
};

$("snap").onclick = function() {
    if (shots.length >= 8) {
        toast("8 photos is enough.", true);
        return;
    }

    shots.push(grab($("vidS"), 480));
    upd();
};

$("save").onclick = function() {
    var n = $("nm").value.trim();
    var r = $("rl").value.trim();

    if (!n || !r) {
        toast("Enter the name and roll number.", true);
        $("nm").focus();
        return;
    }

    $("save").disabled = true;
    $("save").textContent = "Saving…";

    post("/api/students", {
        name: n,
        roll_no: r,
        images: shots
    }).then(function(j) {
        toast("Saved " + n + " (" + j.saved + " face encodings)");
        shots = [];
        $("nm").value = "";
        $("rl").value = "";
        upd();
        refresh();
    }).catch(function(e) {
        toast(e.message, true);
    }).then(function() {
        $("save").textContent = "Save student";
        $("save").disabled = shots.length < 3;
    });
};

$("stuB").onclick = function(e) {
    var id = e.target.getAttribute("data-del");

    if (!id) return;

    if (!confirm("Remove this student and their attendance records?")) return;

    api("/api/students/" + id, {method: "DELETE"})
        .then(function() {
            toast("Student removed");
            refresh();
        })
        .catch(function(x) {
            toast(x.message, true);
        });
};

/* Dashboard data */

var repRows = [];

function refresh() {
    api("/api/stats").then(function(s) {
        $("sT").textContent = s.total;
        $("sP").textContent = s.present;
        $("sA").textContent = s.absent;
        $("sR").textContent = s.rate + "%";
    }).catch(function() {});

    api("/api/students").then(function(rows) {
        var p = rows.filter(function(r) {
            return r.present;
        });

        $("log").innerHTML = p.length ?
            p.map(function(r) {
                return '<li><span>' + esc(r.name) +
                    '<br><small style="color:var(--mut)">' +
                    r.time + ' · ' + r.confidence +
                    '% match</small></span>' + tag(1) + '</li>';
            }).join("") :
            '<li class="empty">No one marked yet. Start scanning.</li>';

        $("stuB").innerHTML = rows.map(function(r) {
            return '<tr><td>' + esc(r.name) +
                '</td><td>' + esc(r.roll_no) +
                '</td><td>' + tag(r.present) +
                '</td><td><button class="btn o sm" data-del="' +
                r.id + '">Remove</button></td></tr>';
        }).join("") ||
        '<tr><td colspan="4" class="empty">No students yet. Enrol the first one above.</td></tr>';

    }).catch(function() {
        toast("Cannot reach the server. Is app.py running?", true);
    });

    loadRep();
}

function loadRep() {
    var d = $("dt").value;
    $("exp").href = "/api/export?date=" + d;

    api("/api/attendance?date=" + d)
        .then(function(j) {
            repRows = j.rows;
            drawRep();
        }).catch(function() {});
}

function drawRep() {
    var q = $("q").value.toLowerCase();
    var f = $("f").value;

    var r = repRows.filter(function(x) {
        if (f === "p" && !x.present) return false;
        if (f === "a" && x.present) return false;

        return !q ||
            x.name.toLowerCase().indexOf(q) > -1 ||
            x.roll_no.toLowerCase().indexOf(q) > -1;
    });

    $("repB").innerHTML = r.map(function(x) {
        return '<tr><td>' + esc(x.name) +
            '</td><td>' + esc(x.roll_no) +
            '</td><td>' + tag(x.present) +
            '</td><td>' + (x.time || "–") +
            '</td><td>' + (x.present ? x.confidence + "%" : "–") +
            '</td></tr>';
    }).join("") ||
    '<tr><td colspan="5" class="empty">No records match.</td></tr>';
}

/* Date, search and tabs */

$("dt").value = new Date().toLocaleDateString("en-CA");

$("dt").onchange = loadRep;
$("q").oninput = drawRep;
$("f").onchange = drawRep;

document.querySelectorAll(".tabs button").forEach(function(b) {
    b.onclick = function() {
        camOff();

        document.querySelectorAll(".tabs button").forEach(function(x) {
            x.setAttribute("aria-selected", x === b);
        });

        ["live", "stu", "rep"].forEach(function(id) {
            $(id).hidden = id !== b.dataset.t;
        });

        refresh();
    };
});

window.addEventListener("scroll", function() {
    $("nav").classList.toggle("s", scrollY > 10);
}, {passive: true});

refresh();
</script>

</body>
</html>