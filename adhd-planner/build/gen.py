#!/usr/bin/env python3
"""Generator Planner ADHD "Fokus" — menghasilkan planner.html dan stickers.html.
Render ke PDF/PNG dengan render.js (Playwright/Chromium)."""
import base64, io, os, random, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "fonts")

# ---------- assets ----------
def font_face():
    out = []
    for w in (400, 500, 600, 700, 800):
        p = os.path.join(FONTDIR, f"plus-jakarta-sans-latin-{w}-normal.woff2")
        b = base64.b64encode(open(p, "rb").read()).decode()
        out.append(f"@font-face{{font-family:'PJS';font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2')}}")
    return "\n".join(out)

def noise_png():
    random.seed(7)
    im = Image.new("RGBA", (180, 180))
    px = im.load()
    for y in range(180):
        for x in range(180):
            v = random.randint(0, 255)
            px[x, y] = (v, v, v, random.randint(0, 34))
    buf = io.BytesIO(); im.save(buf, "PNG")
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

NOISE = noise_png()

# ---------- palette (diambil dari planner lampiran) ----------
ACC = {"ink": "#1c1c1e", "blue": "#2a4ec2", "green": "#0f6e50", "purple": "#8b2b8f",
       "red": "#c2341f", "gold": "#8c5410"}
PILL = {"ink": "#232325", "blue": "#2a4ec2", "green": "#11744f", "purple": "#8b2b8f",
        "red": "#c2341f", "gold": "#875011"}
SPOTS = {
    "blue":   ("#2347d6", [("#63d4ff", "88% 10%", 40), ("#0f1a6e", "50% 62%", 46), ("#7d5cff", "100% 100%", 52)]),
    "green":  ("#13905b", [("#b8f43c", "92% 8%", 38), ("#0a4a5e", "45% 55%", 50), ("#3fd870", "100% 100%", 50)]),
    "purple": ("#8a2cb0", [("#ffa07a", "90% 8%", 38), ("#390d68", "50% 60%", 46), ("#ee4a9a", "100% 100%", 52)]),
    "red":    ("#e3241f", [("#3c0710", "72% 18%", 40), ("#f36a20", "70% 80%", 55), ("#ffbd52", "100% 100%", 45)]),
    "gold":   ("#a8561a", [("#f8d84e", "92% 10%", 40), ("#4c2008", "45% 60%", 48), ("#e3922c", "100% 100%", 50)]),
    "ink":    ("#2a2a2e", [("#5a5a66", "90% 10%", 40), ("#0c0c0e", "50% 60%", 50), ("#3d3d48", "100% 100%", 50)]),
}

def grad(c):
    base, spots = SPOTS[c]
    layers = [f"url({NOISE})"] + [f"radial-gradient(circle at {pos}, {col} 0%, transparent {r}%)" for col, pos, r in spots]
    return ", ".join(layers) + f", {base}"

# ---------- icons (SVG 24x24) ----------
ICONS = {
    "check": '<path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "star": '<path d="M12 2.6l2.9 6 6.6.8-4.9 4.5 1.3 6.5L12 17.1l-5.9 3.3 1.3-6.5L2.5 9.4l6.6-.8z" fill="#fff"/>',
    "heart": '<path d="M12 20.3s-7.6-4.6-7.6-10.4A4.2 4.2 0 0 1 12 7.4a4.2 4.2 0 0 1 7.6 2.5c0 5.8-7.6 10.4-7.6 10.4z" fill="#fff"/>',
    "bolt": '<path d="M13.5 2L4.5 13.6h6.6L10 22l9.5-12h-6.8z" fill="#fff"/>',
    "sparkle": '<path d="M12 2.5l2.2 7.3 7.3 2.2-7.3 2.2-2.2 7.3-2.2-7.3L2.5 12l7.3-2.2z" fill="#fff"/>',
    "moon": '<path d="M19.5 14.6A8 8 0 1 1 9.4 4.5a6.4 6.4 0 0 0 10.1 10.1z" fill="#fff"/>',
    "sun": '<circle cx="12" cy="12" r="4.3" fill="#fff"/><g stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M12 2.5v2.3M12 19.2v2.3M2.5 12h2.3M19.2 12h2.3M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></g>',
    "cloud": '<path d="M7.2 18.5h10a4.2 4.2 0 0 0 .6-8.4 6 6 0 0 0-11.5 1.3 3.6 3.6 0 0 0 .9 7.1z" fill="#fff"/>',
    "drop": '<path d="M12 2.8s6.3 6.8 6.3 11.4a6.3 6.3 0 0 1-12.6 0C5.7 9.6 12 2.8 12 2.8z" fill="#fff"/>',
    "pill": '<g transform="rotate(-40 12 12)"><rect x="3" y="8.3" width="18" height="7.4" rx="3.7" fill="none" stroke="#fff" stroke-width="2.3"/><path d="M12 8.3h5.3a3.7 3.7 0 0 1 0 7.4H12z" fill="#fff"/></g>',
    "clock": '<circle cx="12" cy="12" r="8.6" fill="none" stroke="#fff" stroke-width="2.3"/><path d="M12 7.2V12l3.3 2.2" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round"/>',
    "bell": '<path d="M6.2 16.2v-5a5.8 5.8 0 0 1 11.6 0v5l1.7 2H4.5z" fill="#fff"/><path d="M10 20.2a2 2 0 0 0 4 0" fill="none" stroke="#fff" stroke-width="2.2"/>',
    "home": '<path d="M3.5 11.2L12 4l8.5 7.2V20h-5.6v-5.6H9.1V20H3.5z" fill="#fff"/>',
    "coin": '<circle cx="12" cy="12" r="8.8" fill="none" stroke="#fff" stroke-width="2.3"/><text x="12" y="15.6" font-family="PJS" font-weight="800" font-size="9.5" fill="#fff" text-anchor="middle">Rp</text>',
    "cal": '<rect x="3.8" y="5.2" width="16.4" height="15" rx="3" fill="none" stroke="#fff" stroke-width="2.3"/><path d="M3.8 10h16.4M8.3 3v4M15.7 3v4" stroke="#fff" stroke-width="2.3" stroke-linecap="round"/>',
    "flame": '<path d="M12 2.5c.6 3.6 5.6 5.6 5.6 11a5.6 5.6 0 0 1-11.2 0c0-3 1.7-4.6 2.5-6.6 1 .9 1.8 2.1 2 3.6C12.4 8 12.6 5.4 12 2.5z" fill="#fff"/>',
    "bat3": '<rect x="2.5" y="7" width="17" height="10" rx="2.6" fill="none" stroke="#fff" stroke-width="2"/><rect x="20" y="10" width="2" height="4" rx="1" fill="#fff"/><rect x="5" y="9.5" width="3.4" height="5" rx="1" fill="#fff"/><rect x="9.3" y="9.5" width="3.4" height="5" rx="1" fill="#fff"/><rect x="13.6" y="9.5" width="3.4" height="5" rx="1" fill="#fff"/>',
    "bat2": '<rect x="2.5" y="7" width="17" height="10" rx="2.6" fill="none" stroke="#fff" stroke-width="2"/><rect x="20" y="10" width="2" height="4" rx="1" fill="#fff"/><rect x="5" y="9.5" width="3.4" height="5" rx="1" fill="#fff"/><rect x="9.3" y="9.5" width="3.4" height="5" rx="1" fill="#fff"/>',
    "bat1": '<rect x="2.5" y="7" width="17" height="10" rx="2.6" fill="none" stroke="#fff" stroke-width="2"/><rect x="20" y="10" width="2" height="4" rx="1" fill="#fff"/><rect x="5" y="9.5" width="3.4" height="5" rx="1" fill="#fff"/>',
    "brain": '<path d="M9 4.5a3 3 0 0 0-3 3 3 3 0 0 0-1.5 5.3A3.2 3.2 0 0 0 8 18.8a2.6 2.6 0 0 0 4 .8V5.6A2.8 2.8 0 0 0 9 4.5zM15 4.5a3 3 0 0 1 3 3 3 3 0 0 1 1.5 5.3 3.2 3.2 0 0 1-3.5 6 2.6 2.6 0 0 1-4 .8V5.6a2.8 2.8 0 0 1 3-1.1z" fill="#fff"/>',
    "timer": '<circle cx="12" cy="13.5" r="7.6" fill="none" stroke="#fff" stroke-width="2.3"/><path d="M12 9.5v4l2.6 1.6M9.5 2.8h5" fill="none" stroke="#fff" stroke-width="2.3" stroke-linecap="round"/>',
}

def icon(name, size=18):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" style="flex:none">{ICONS[name]}</svg>'

# ---------- page registry ----------
SECTIONS = [  # key, label, color
    ("isi", "Isi", "ink"), ("rencana", "Rencana", "blue"), ("fokus", "Fokus", "red"),
    ("diri", "Diri", "purple"), ("rumah", "Rumah & Uang", "green"), ("catatan", "Catatan", "gold"),
    ("stiker", "Stiker", "gold"),
]
SEC_COLOR = {k: c for k, _, c in SECTIONS}

PAGES = []  # (key, section, title, fn)
def page(key, section, title):
    def deco(fn):
        PAGES.append((key, section, title, fn)); return fn
    return deco

def num(key):
    for i, p in enumerate(PAGES, 1):
        if p[0] == key: return i
    raise KeyError(key)

SEC_START = {"isi": "toc", "rencana": "div-rencana", "fokus": "div-fokus", "diri": "div-diri",
             "rumah": "div-rumah", "catatan": "div-catatan", "stiker": "stiker1"}

# ---------- components ----------
def nav(section, n):
    pills = []
    for k, lab, c in SECTIONS:
        on = (k == section) or (section == "catatan" and False)
        cls = "pill on" if on else "pill"
        style = f' style="background:{PILL[c]};border-color:{PILL[c]}"' if on else ""
        pills.append(f'<a class="{cls}" href="#p{num(SEC_START[k])}"{style}>{lab}</a>')
    total = len(PAGES)
    prev_n = max(1, n - 1); next_n = min(total, n + 1)
    arrows = (f'<a class="arr" href="#p{prev_n}"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M6.5 1.5L3 5l3.5 3.5" fill="none" stroke="#222" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>'
              f'<a class="arr" href="#p{next_n}"><svg width="10" height="10" viewBox="0 0 10 10"><path d="M3.5 1.5L7 5 3.5 8.5" fill="none" stroke="#222" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg></a>')
    return f'<div class="nav"><div>{"".join(pills)}</div><div class="arrs">{arrows}</div></div>'

def footer(n):
    return (f'<div class="foot"><span>Fokus · Planner ADHD</span><span>Untuk pemakaian pribadi. Mohon tidak dijual ulang.</span>'
            f'<span>{n}</span></div>')

def header(title, sub, card_label, color, card_body=None):
    body = card_body if card_body is not None else '<div class="inbox"></div>'
    return (f'<div class="hd"><div><h1>{title}</h1><div class="sub">{sub}</div></div>'
            f'<div class="card" style="background:{grad(color)}"><div class="cl">{card_label}</div>{body}</div></div>')

def h2(t, small=""):
    s = f' <span class="h2s">{small}</span>' if small else ""
    return f'<div class="h2">{t}{s}</div>'

def checks(n, h=34, items=None):
    items = items or []
    out = []
    for i in range(n):
        txt = items[i] if i < len(items) else ""
        out.append(f'<div class="ck" style="height:{h}px"><span class="cb"></span><span class="ln">{txt}</span></div>')
    return "".join(out)

def lines(n, h=32):
    return "".join(f'<div class="line" style="height:{h}px"></div>' for _ in range(n))

def box(h, inner="", extra=""):
    return f'<div class="box" style="height:{h}px;{extra}">{inner}</div>'

def field(label, w="100%"):
    return f'<div class="fld" style="width:{w}"><div class="lbl">{label}</div><div class="fl"></div></div>'

def dots(n=5, size=13, gap=5):
    return "".join(f'<span class="dot" style="width:{size}px;height:{size}px;margin-right:{gap}px"></span>' for _ in range(n))

def table(cols, nrows, h=26, prefill=None, accent=None):
    prefill = prefill or []
    th = "".join(f'<th style="width:{w};text-align:{a}">{name}</th>' for name, w, a in cols)
    body = []
    for r in range(nrows):
        row = prefill[r] if r < len(prefill) else [""] * len(cols)
        tds = []
        for ci, (name, w, a) in enumerate(cols):
            v = row[ci] if ci < len(row) else ""
            tds.append(f'<td style="height:{h}px;text-align:{a}">{v}</td>')
        body.append("<tr>" + "".join(tds) + "</tr>")
    return f'<table class="tbl"><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table>'

CB = '<span class="cb sm"></span>'

def wrap(n, section, inner, cls=""):
    c = SEC_COLOR[section]
    return (f'<section class="page {cls}" id="p{n}" style="--a:{ACC[c]};--c:{PILL[c]}">'
            f'{nav(section, n)}<div class="content">{inner}</div>{footer(n)}</section>')

# ================= PAGES =================

@page("cover", "isi", "Sampul")
def p_cover(n):
    cards = [("Rencana", "Tahun, bulan, minggu, hari", "blue", "div-rencana"),
             ("Fokus", "Pecah tugas, prioritas, timer", "red", "div-fokus"),
             ("Diri", "Kebiasaan, mood, obat, SOS", "purple", "div-diri"),
             ("Rumah & Uang", "Anggaran, makan, bersih", "green", "div-rumah")]
    cs = "".join(f'<a class="mini" href="#p{num(t)}" style="background:{grad(c)}"><b>{a}</b><span>{b}</span></a>' for a, b, c, t in cards)
    return f'''<section class="page" id="p{n}">
    <div class="cover" style="background:{grad("red")}">
      <div class="ct">Planner ADHD · tanpa tanggal</div>
      <div class="cbig">Fokus</div>
      <div class="ctag">Otak boleh ramai.<br>Hidup tetap jalan, satu langkah kecil.</div>
      <div class="stk-cover">{sticker_html(STK["kamubisa"], 1.25)}</div>
    </div>
    <div class="minis">{cs}</div>
    <div class="owner"><div style="flex:1;margin-right:32px"><div class="lbl">Planner ini milik</div><div class="fl" style="height:30px"></div></div>
    <div style="width:233px"><div class="lbl">Mulai dipakai</div><div class="fl" style="height:30px"></div></div></div>
    </section>'''

@page("toc", "isi", "Daftar isi")
def p_toc(n):
    groups = [
        ("Mulai", "ink", ["howto", "brain", "dopamin"]),
        ("Rencana", "blue", ["year", "month", "week", "day", "dump", "reset"]),
        ("Fokus", "red", ["breakdown", "matrix", "session", "goals", "project", "ideas"]),
        ("Diri", "purple", ["habits", "mood", "meds", "routine", "sos", "wins"]),
        ("Rumah & Uang", "green", ["budget", "spend", "wait48", "bills", "meals", "clean"]),
        ("Catatan", "gold", ["notes", "dots", "stiker1", "stiker2"]),
    ]
    titles = {p[0]: p[2] for p in PAGES}
    rows = []
    for name, c, keys in groups:
        items = "".join(f'<a class="tr" href="#p{num(k)}"><span>{titles[k]}</span><b style="color:{ACC[c]}">{num(k)}</b></a>' for k in keys)
        rows.append(f'<div class="tg"><a class="tcard" href="#p{num(keys[0]) if name in ("Mulai","Catatan") else num(SEC_START[{"Rencana":"rencana","Fokus":"fokus","Diri":"diri","Rumah & Uang":"rumah"}[name]])}" style="background:{grad(c)}">{name}</a><div class="titems">{items}</div></div>')
    inner = f'<div class="hd" style="height:auto;margin-bottom:18px"><div><h1>Daftar isi</h1><div class="sub">Ketuk judul untuk langsung ke halamannya. Ketuk tab di atas untuk pindah bagian.</div></div></div>' + "".join(rows)
    return wrap(n, "isi", inner)

@page("howto", "isi", "Cara pakai")
def p_howto(n):
    def card(t, items):
        li = "".join(f"<li>{x}</li>" for x in items)
        return f'<div class="hcard"><div class="ht">{t}</div><ol>{li}</ol></div>'
    inner = header("Cara pakai", "Pilih cara yang paling cocok. Tidak ada cara yang salah.", "Hari pertama", "ink") + f'''
    <div class="g2" style="margin-top:22px">
      {card("Dicetak", ["Cetak di kertas A4, skala 100% atau “Fit to page”.", "Cetak hanya halaman yang kamu perlu, sesering yang kamu mau (mis. Harian 7×).", "Kertas 100 gsm ke atas supaya tinta tidak tembus.", "Halaman stiker bisa dicetak di kertas stiker A4 lalu digunting."])}
      {card("Di iPad / tablet", ["Impor PDF ke GoodNotes, Notability, Noteshelf atau Samsung Notes.", "Ketuk tab di atas & tombol ‹ › untuk pindah halaman (aktifkan mode baca bila perlu).", "Duplikat halaman yang dipakai berulang: Harian, Mingguan, Sesi Fokus.", "Stiker: pakai laso → salin → tempel, atau impor file PNG di folder stiker."])}
      {card("Mulai pelan (khusus ADHD)", ["Minggu 1: pakai hanya halaman <b>Harian</b> + <b>Brain dump</b>.", "Minggu 2: tambahkan <b>Tracker kebiasaan</b> dengan 3 kebiasaan saja.", "Minggu 3: coba <b>Pecah tugas</b> & <b>Sesi fokus</b> untuk 1 tugas besar.", "Minggu 4: isi <b>Anggaran</b> dan lakukan <b>Reset mingguan</b>."])}
      {card("Aturan baik hati", ["Bolong sehari itu normal. Lanjutkan saja hari ini, jangan mengulang dari awal.", "Halaman kosong bukan kegagalan; planner ini alat, bukan ujian.", "Pakai warna & stiker sebanyak yang kamu suka. Bikin seru = lebih mungkin dipakai.", "Simpan planner di tempat yang terlihat (meja, layar utama tablet)."])}
    </div>'''
    return wrap(n, "isi", inner)

@page("brain", "isi", "Kenali otakku")
def p_brain(n):
    def b(t, sub, h, c="var(--a)"):
        return f'<div>{h2(t, sub)}{box(h, lines(int(h/32)-0, 32) if False else "")}</div>'
    chips = lambda xs: "".join(f'<span class="chip">{x}</span>' for x in xs)
    inner = header("Kenali otakku", "Isi sekali, baca lagi saat merasa “kok aku begini terus”.", "Nama panggilanku", "ink") + f'''
    <div class="g2" style="margin-top:20px;row-gap:16px">
      <div>{h2("Kekuatanku", "superpower ADHD-ku")}{box(212)}</div>
      <div>{h2("Yang bikin aku terdistraksi", "pemicu")}{box(212)}</div>
      <div>{h2("Yang membantuku fokus", "musik, tempat, teman")}{box(212)}</div>
      <div>{h2("Tanda aku mulai overwhelm", "badan & pikiran")}{box(212)}</div>
    </div>
    <div style="margin-top:18px">{h2("Energiku paling tinggi saat", "lingkari")}<div>{chips(["Pagi", "Siang", "Sore", "Malam", "Tidak menentu"])}</div></div>
    <div style="margin-top:14px">{h2("Cara aku suka diingatkan", "lingkari")}<div>{chips(["Alarm HP", "Sticky note", "Teman / body double", "Kalender", "Visual di dinding", "Timer"])}</div></div>
    <div class="g2" style="margin-top:18px">
      <div>{h2("Kalau aku menunda, biasanya karena…")}{checks(4, 38, ["Tugas terlalu besar / tidak jelas", "Takut hasilnya tidak sempurna", "Membosankan, kurang menarik", "Lelah atau lapar"])}</div>
      <div>{h2("Yang bisa kulakukan")}{checks(4, 38, ["Pecah jadi langkah 2 menit", "Targetkan “cukup baik”, bukan sempurna", "Tambah musik / hadiah / tantangan", "Makan, minum, istirahat 10 menit"])}</div>
    </div>'''
    return wrap(n, "isi", inner)

@page("dopamin", "isi", "Menu dopamin")
def p_dopamin(n):
    def m(t, sub, ex, c):
        exs = "".join(f'<div class="ex">{e}</div>' for e in ex)
        return (f'<div class="menu"><div class="mh" style="background:{grad(c)}"><b>{t}</b><span>{sub}</span></div>'
                f'<div class="mb">{exs}{lines(4, 30)}</div></div>')
    inner = header("Menu dopamin", "Daftar hal yang menyenangkan & sehat. Pilih dari menu saat butuh semangat, bukan scroll tanpa henti.", "Favoritku", "ink") + f'''
    <div class="g2" style="margin-top:20px;row-gap:16px">
      {m("Pembuka", "5–10 menit, cepat naik semangat", ["Joget 1 lagu favorit", "Cuci muka air dingin"], "red")}
      {m("Hidangan utama", "mengisi energi lebih lama", ["Jalan kaki 20 menit", "Masak / gambar / main musik"], "blue")}
      {m("Lauk pendamping", "dilakukan sambil kerja", ["Playlist fokus / brown noise", "Fidget, kopi, camilan"], "green")}
      {m("Pencuci mulut", "hati-hati, pakai timer!", ["Scroll medsos maks. 15 menit", "Main game 1 ronde"], "purple")}
    </div>
    <div style="margin-top:16px">{m("Menu spesial", "sesekali, sebagai hadiah besar", ["Nonton konser / bioskop", "Jalan-jalan ke tempat baru"], "gold")}</div>'''
    return wrap(n, "isi", inner)

# ---------- divider ----------
DIVIDERS = {
    "rencana": dict(color="blue", title="Rencana", tag="Lihat gambaran besar, lalu fokus ke hari ini.",
        pages=["year", "month", "week", "day", "dump", "reset"], stk="istirahat",
        tasks=[("Setiap pagi · 5 menit", ["Buka halaman <b>Harian</b>, tulis maksimal <b>3 tugas wajib</b>.", "Lingkari level energi, centang obat & air.", "Blok waktu hanya untuk 1–2 hal penting; sisakan ruang kosong."]),
               ("Setiap malam · 3 menit", ["Centang yang selesai. Pindahkan sisanya ke besok tanpa rasa bersalah.", "Tulis 1 <b>menang kecil</b> hari ini."]),
               ("Setiap Minggu · 20 menit", ["Tuang isi kepala di <b>Brain dump</b>, lalu sortir ke 4 kotak.", "Isi <b>Mingguan</b> dan jalankan checklist <b>Reset mingguan</b>."]),
               ("Awal bulan · 15 menit", ["Isi tanggal di <b>Bulanan</b>; catat janji, ulang tahun, tagihan.", "Pilih 3 prioritas bulan ini, tulis juga di <b>Tahun sekilas</b>."])],
        tip="Tulis tugas sebagai kalimat kerja yang jelas: “Kirim email revisi ke Bu Rina”, bukan cuma “email”."),
    "fokus": dict(color="red", title="Fokus", tag="Tugas besar jadi kecil. Mulai jadi lebih mudah.",
        pages=["breakdown", "matrix", "session", "goals", "project", "ideas"], stk="selesai",
        tasks=[("Saat tugas terasa terlalu besar", ["Buka <b>Pecah tugas</b>: pecah sampai tiap langkah ≤ 15 menit.", "Langkah pertama harus ≤ 2 menit (mis. “buka file”)."]),
               ("Saat semua terasa penting", ["Masukkan semua ke <b>Matriks prioritas</b>; kerjakan kotak merah dulu."]),
               ("Setiap mulai kerja", ["Isi <b>Sesi fokus</b>: 1 tugas, timer 10/15/25 menit, siapkan hadiah.", "Distraksi muncul? Tulis di parkir pikiran, lanjut kerja."]),
               ("Saat terjebak hyperfocus", ["Pasang alarm tiap 60 menit: berdiri, minum, lihat jam.", "Tulis ‘titik berhenti’ supaya mudah dilanjutkan nanti."]),
               ("Setiap bulan", ["Perbarui <b>Tujuan</b> (maks. 3) dan warnai kotak progres.", "Cek <b>Parkir ide</b>: pilih 1 ide untuk dicoba, lepaskan sisanya."])],
        tip="Kalikan perkiraan waktumu 1,5×. Otak ADHD sering salah menebak durasi (time blindness)."),
    "diri": dict(color="purple", title="Diri", tag="Rawat otak & badan dulu. Produktif menyusul.",
        pages=["habits", "mood", "meds", "routine", "sos", "wins"], stk="harini",
        tasks=[("Setiap hari · 2 menit", ["Centang <b>Tracker kebiasaan</b> (mulai 3 saja).", "Warnai mood, energi & fokus; catat obat dan jam tidur."]),
               ("Pagi & malam", ["Ikuti checklist <b>Rutinitas</b>. Kalau dicetak, tempel di cermin/pintu.", "Siapkan barang besok di ‘launch pad’ sebelum tidur."]),
               ("Saat overwhelm", ["Buka <b>Kit SOS</b>, ikuti langkah 1–5 pelan-pelan.", "Pilih 1 hal dari menu perawatan diri."]),
               ("Setiap minggu", ["Tulis minimal 3 hal di <b>Menang kecil</b>, sekecil apa pun."]),
               ("Setiap bulan", ["Lihat pola di <b>Mood & energi</b>: hari apa paling berat? Apa pemicunya?", "Bawa catatan <b>Obat & tidur</b> saat kontrol ke dokter / psikolog."])],
        tip="Lupa sehari bukan gagal. Aturannya cuma satu: usahakan jangan bolong dua hari berturut-turut."),
    "rumah": dict(color="green", title="Rumah & Uang", tag="Rumah cukup rapi, dompet tetap tenang.",
        pages=["budget", "spend", "wait48", "bills", "meals", "clean"], stk="hemat",
        tasks=[("Awal bulan · 20 menit", ["Isi <b>Anggaran</b>; sisihkan pos ‘jajan bebas’ supaya tidak merasa dikekang.", "Cek <b>Langganan</b>: batalkan yang tidak dipakai 30 hari terakhir."]),
               ("Setiap hari · 2 menit", ["Catat pengeluaran di <b>Catatan pengeluaran</b> (foto struk juga boleh)."]),
               ("Mau beli yang tidak direncanakan", ["Tulis dulu di <b>Daftar tunggu 48 jam</b>. Masih mau setelah 2 hari? Baru beli."]),
               ("Setiap Minggu & setiap hari", ["Minggu: isi <b>Rencana makan</b> + daftar belanja.", "Setiap hari 15 menit: bersihkan 1 zona sesuai jadwal <b>Bersih 15 menit</b>."])],
        tip="Pasang pengingat tagihan 3 hari sebelum jatuh tempo, bukan di hari H."),
    "catatan": dict(color="gold", title="Catatan", tag="Tempat bebas untuk ide, coretan, dan stiker.",
        pages=["notes", "dots", "stiker1", "stiker2"], stk="bangga",
        tasks=[("Catatan & dot grid", ["Halaman bergaris untuk rapat, kuliah, telepon penting.", "Dot grid untuk mind map, sketsa, atau tracker buatanmu sendiri."]),
               ("Stiker di iPad", ["Laso stiker di halaman Stiker → salin → tempel di halaman mana saja.", "Atau impor PNG dari file <b>Stiker-PNG-Fokus.zip</b> ke koleksi stiker aplikasi."]),
               ("Stiker cetak", ["Cetak halaman stiker di kertas stiker A4, gunting mengikuti garis putih."]),
               ("Sistem hadiah", ["Tempel stiker setiap kali tugas selesai. 10 stiker = 1 hadiah dari Menu dopamin."])],
        tip="Pakai stiker warna yang sama dengan bagiannya: biru = rencana, merah = fokus, ungu = diri, hijau = rumah & uang."),
}

def make_divider(sec):
    d = DIVIDERS[sec]
    def fn(n):
        titles = {p[0]: p[2] for p in PAGES}
        items = "".join(f'<a class="tr sm" href="#p{num(k)}"><span>{titles[k]}</span><b>{num(k)}</b></a>' for k in d["pages"])
        tasks = "".join(f'<div class="task"><div class="tk">{t}</div><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for t, xs in d["tasks"])
        inner = f'''
        <div class="dv" style="background:{grad(d["color"])}">
          <div class="ct">Bagian</div><div class="dbig">{d["title"]}</div><div class="ctag">{d["tag"]}</div>
          <div class="stk-div">{sticker_html(STK[d["stk"]], 1.15)}</div>
        </div>
        <div class="dgrid">
          <div><div class="h2">Isi bagian ini</div>{items}
            <div class="tip"><div class="tk">Tip ADHD</div>{d["tip"]}</div></div>
          <div><div class="h2">Tugasmu di bagian ini</div>{tasks}</div>
        </div>'''
        return wrap(n, sec, inner)
    return fn

def add_divider(sec):
    PAGES.append((f"div-{sec}", sec, f"Bagian {DIVIDERS[sec]['title']}", make_divider(sec)))

# ---------- RENCANA ----------
add_divider("rencana")

@page("year", "rencana", "Tahun sekilas")
def p_year(n):
    months = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    cells = "".join(f'<div><div class="h2" style="margin-bottom:6px">{m}</div>{box(178)}</div>' for m in months)
    inner = header("Tahun sekilas", "Catat acara besar, libur, ulang tahun dan pengeluaran besar.", "Tahun", "blue") + f'<div class="g3" style="margin-top:20px;row-gap:12px">{cells}</div>'
    return wrap(n, "rencana", inner)

@page("month", "rencana", "Bulanan")
def p_month(n):
    days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    head = "".join(f"<div>{d}</div>" for d in days)
    cells = "".join('<div class="mc"><span class="md"></span></div>' for _ in range(42))
    inner = header("Bulanan", "Isi tanggal sesuai bulanmu. Tandai tagihan & janji dengan stiker.", "Bulan", "blue") + f'''
    <div class="mcal" style="margin-top:20px"><div class="mhead">{head}</div><div class="mgrid">{cells}</div></div>
    <div class="g2" style="margin-top:16px">
      <div>{h2("3 prioritas bulan ini")}{checks(3, 34)}</div>
      <div>{h2("Catatan")}{box(102)}</div>
    </div>'''
    return wrap(n, "rencana", inner)

@page("week", "rencana", "Mingguan")
def p_week(n):
    days = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
    def day(d):
        return f'<div><div class="dh"><span class="h2" style="margin:0">{d}</span><span class="en">energi {dots(5, 11, 4)}</span></div>{checks(4, 35)}</div>'
    blocks = "".join(day(d) for d in days)
    inner = header("Mingguan", "Sisakan ruang kosong. Tidak semua hari harus penuh.", "Minggu ke / tanggal", "blue") + f'''
    <div class="g2" style="margin-top:18px">
      <div>{h2("Fokus minggu ini")}{checks(3, 34)}</div>
      <div>{h2("Paling penting minggu ini", "kalau cuma 1 yang selesai")}{box(102)}</div>
    </div>
    <div class="g2" style="margin-top:14px;row-gap:14px">{blocks}
      <div>{h2("Jangan lupa", "janji, bayar, beli")}{lines(4, 35)}</div>
    </div>'''
    return wrap(n, "rencana", inner)

@page("day", "rencana", "Harian")
def p_day(n):
    hours = [f"{h:02d}.00" for h in range(6, 23)]
    sched = "".join(f'<div class="hr"><span>{h}</span><i></i></div>' for h in hours)
    water = "".join(f'<span class="drop">{icon("drop", 15).replace("#fff", "none").replace("<path", "<path stroke=\'#2a4ec2\' stroke-width=\'1.6\'")}</span>' for _ in range(8))
    inner = header("Harian", "Cukup 3 hal wajib. Sisanya bonus.", "Hari & tanggal", "blue") + f'''
    <div class="strip">
      <div><div class="lbl">Energi</div>{dots(5, 15, 5)}</div>
      <div><div class="lbl">Mood</div>{dots(5, 15, 5)}</div>
      <div><div class="lbl">Obat</div><span class="mini-ck">{CB} pagi</span><span class="mini-ck">{CB} siang</span><span class="mini-ck">{CB} malam</span></div>
      <div><div class="lbl">Air putih</div>{water}</div>
    </div>
    <div class="dcols">
      <div>
        {h2("3 wajib hari ini", "yang paling penting")}{checks(3, 36)}
        <div style="height:12px"></div>{h2("Kalau sempat", "bonus")}{checks(4, 31)}
        <div style="height:12px"></div>{h2("Jangan lupa")}{checks(3, 31)}
        <div style="height:12px"></div>{h2("Makan")}<div class="meals"><div><div class="lbl">Pagi</div><div class="fl"></div></div><div><div class="lbl">Siang</div><div class="fl"></div></div><div><div class="lbl">Malam</div><div class="fl"></div></div></div>
        <div style="height:14px"></div>{h2("Menang kecil hari ini", "sekecil apa pun")}{box(190)}
      </div>
      <div>{h2("Jadwal", "blok waktu, jangan dipenuhi semua")}<div class="sched">{sched}</div></div>
    </div>'''
    return wrap(n, "rencana", inner)

@page("dump", "rencana", "Brain dump")
def p_dump(n):
    quad = [("Kerjakan hari ini", "red"), ("Jadwalkan", "blue"), ("Nanti saja", "gold"), ("Lepaskan", "purple")]
    q = "".join(f'<div class="qd"><div class="qh" style="color:{ACC[c]}">{t}</div>{lines(4, 27)}</div>' for t, c in quad)
    inner = header("Brain dump", "Tuang semua isi kepala tanpa disaring. Setelah itu baru disortir.", "Tanggal", "blue") + f'''
    <div style="margin-top:20px">{h2("Semua yang ada di kepalaku", "tugas, ide, khawatir, belanjaan…")}<div class="box dotbg" style="height:470px"></div></div>
    <div style="margin-top:16px">{h2("Sortir", "pindahkan tiap item ke salah satu kotak")}<div class="g2" style="row-gap:12px">{q}</div></div>'''
    return wrap(n, "rencana", inner)

@page("reset", "rencana", "Reset mingguan")
def p_reset(n):
    inner = header("Reset mingguan", "20–30 menit tiap akhir pekan. Putar musik, siapkan camilan, centang satu per satu.", "Tanggal reset", "blue") + f'''
    <div class="g2" style="margin-top:20px">
      <div>
        {h2("1. Lihat ke belakang")}{checks(5, 35, ["Centang tugas yang selesai minggu ini", "Tulis 3 menang kecil di halaman Menang kecil", "Apa yang bikin minggu ini berat?", "Apa yang ternyata membantu?", "Beri diriku apresiasi (stiker!)"])}
        <div style="height:12px"></div>{h2("2. Rapikan")}{checks(6, 35, ["Kosongkan tas & dompet dari sampah/struk", "Catat struk ke Catatan pengeluaran", "Bersihkan meja kerja 10 menit", "Cucian: cuci, jemur, lipat", "Hapus foto/screenshot tidak perlu", "Brain dump isi kepala"])}
      </div>
      <div>
        {h2("3. Siapkan minggu depan")}{checks(7, 35, ["Cek kalender & janji minggu depan", "Isi halaman Mingguan", "Pilih 1 hal paling penting", "Rencana makan + daftar belanja", "Cek tagihan yang jatuh tempo", "Isi ulang obat / kebutuhan rutin", "Siapkan baju untuk Senin"])}
        <div style="height:12px"></div>{h2("Energi minggu ini")}<div style="margin:6px 0 14px">{dots(10, 18, 6)}</div>
        {h2("Hadiahku setelah reset")}{box(66)}
      </div>
    </div>
    <div style="margin-top:16px">{h2("Catatan untuk diriku minggu depan")}{box(330)}</div>'''
    return wrap(n, "rencana", inner)

# ---------- FOKUS ----------
add_divider("fokus")

@page("breakdown", "fokus", "Pecah tugas")
def p_breakdown(n):
    def blk(i):
        cols = [("#", "26px", "center"), ("Langkah kecil (≤ 15 menit)", "auto", "left"), ("Menit", "56px", "center"), ("× 1,5", "56px", "center"), ("✓", "34px", "center")]
        pre = [[str(r + 1), "", "", "", CB] for r in range(8)]
        return f'''<div class="ob">
          <div class="obh"><div style="flex:1">{field("Tugas besar")}</div><div style="width:150px;margin-left:16px">{field("Deadline")}</div></div>
          <div class="g2" style="margin-top:10px"><div>{field("Langkah pertama (≤ 2 menit)")}</div><div>{field("Hadiah kalau selesai")}</div></div>
          <div style="margin-top:10px">{table(cols, 8, 29, pre)}</div></div>'''
    inner = header("Pecah tugas", "Tugas besar bikin otak beku. Pecah sampai langkah pertamanya terasa gampang.", "Hari ini aku mulai", "red") + f'<div style="margin-top:18px">{blk(1)}</div><div style="margin-top:20px">{blk(2)}</div>'
    return wrap(n, "fokus", inner)

@page("matrix", "fokus", "Matriks prioritas")
def p_matrix(n):
    q = [("Kerjakan sekarang", "Penting & mendesak", "red"), ("Jadwalkan", "Penting, tidak mendesak", "blue"),
         ("Minta bantuan / cepat beres", "Mendesak, tidak penting", "purple"), ("Hapus / nanti", "Tidak penting, tidak mendesak", "gold")]
    cells = "".join(f'<div class="mx"><div class="mxh" style="background:{grad(c)}"><b>{t}</b><span>{s}</span></div><div class="mxb">{checks(8, 36)}</div></div>' for t, s, c in q)
    inner = header("Matriks prioritas", "Saat semua terasa penting: pilah dulu, lalu kerjakan kotak merah.", "Minggu / tanggal", "red") + f'''
    <div class="mxg" style="margin-top:18px">{cells}</div>
    <div class="tip" style="margin-top:14px"><div class="tk">Cara pakai</div>Kotak biru sering terlupakan padahal paling berharga (olahraga, belajar, kesehatan). Jadwalkan minimal 1 dari kotak biru di halaman Mingguan.</div>'''
    return wrap(n, "fokus", inner)

@page("session", "fokus", "Sesi fokus")
def p_session(n):
    tomato = lambda: "".join(f'<span class="tom"></span>' for _ in range(4))
    cols = [("Tugas", "auto", "left"), ("Timer (warnai)", "112px", "center"), ("Mulai", "58px", "center"), ("Selesai", "58px", "center"), ("Hadiah", "120px", "left")]
    pre = [["", tomato(), "", "", ""] for _ in range(9)]
    setup = ["HP di ruangan lain / mode fokus", "Air minum & camilan siap", "Tab & aplikasi lain ditutup", "Musik / brown noise menyala", "Body double (teman / video call / video ‘study with me’)", "Tahu persis langkah pertamanya"]
    inner = header("Sesi fokus", "Satu tugas, satu timer. Boleh pendek: 10 menit tetap dihitung!", "Tanggal", "red") + f'''
    <div class="g2" style="margin-top:18px">
      <div>{h2("Sebelum mulai", "centang yang siap")}{checks(6, 30, setup)}</div>
      <div>{h2("Pilih timer")}<div class="tchips"><span class="chip">10 mnt</span><span class="chip">15 mnt</span><span class="chip">25 mnt</span><span class="chip">45 mnt</span></div>
      <div style="height:8px"></div>{h2("Istirahat di antaranya", "5 menit, jauh dari layar")}{box(104)}</div>
    </div>
    <div style="margin-top:16px">{h2("Catatan sesi")}{table(cols, 9, 30, pre)}</div>
    <div style="margin-top:14px">{h2("Parkir pikiran", "distraksi yang muncul, tulis lalu kembali kerja")}{box(250, "", "background-image:repeating-linear-gradient(#f2f3f3 0 27px,#d9dcde 27px 28px)")}</div>'''
    return wrap(n, "fokus", inner)

@page("goals", "fokus", "Tujuan")
def p_goals(n):
    def g(i):
        prog = "".join(f'<div class="pg"><span></span><em>{p}%</em></div>' for p in range(10, 101, 10))
        return f'''<div class="gl"><div class="h2">Tujuan {i}</div>
        <div class="obh"><div style="flex:1">{field("Aku ingin")}</div><div style="width:190px;margin-left:22px">{field("Target selesai")}</div></div>
        <div class="g2" style="margin-top:8px"><div><div class="lbl">Langkah kecil</div>{checks(4, 29)}</div><div><div class="lbl">Kenapa ini penting buatku</div>{box(108)}</div></div>
        <div class="pgs">{prog}</div></div>'''
    inner = header("Tujuan", "Tiga tujuan sudah cukup. Warnai satu kotak setiap kali maju.", "Fokus utamaku", "red") + "".join(f'<div style="margin-top:16px">{g(i)}</div>' for i in (1, 2, 3))
    return wrap(n, "fokus", inner)

@page("project", "fokus", "Rencana proyek")
def p_project(n):
    cols = [("Tahap", "auto", "left"), ("Target tanggal", "110px", "center"), ("Siapa", "90px", "center"), ("✓", "36px", "center")]
    pre = [["", "", "", CB] for _ in range(11)]
    inner = header("Rencana proyek", "Proyek jadi nyata kalau tahu kapan disebut ‘selesai’.", "Nama proyek", "red") + f'''
    <div class="obh" style="margin-top:18px"><div style="flex:1">{field("Selesai artinya…", "100%")}</div><div style="width:170px;margin-left:22px">{field("Deadline")}</div></div>
    <div style="margin-top:16px">{h2("Tahapan")}{table(cols, 11, 30, pre)}</div>
    <div class="g2" style="margin-top:16px">
      <div>{h2("Hambatan yang mungkin muncul")}{box(130)}</div>
      <div>{h2("Solusi / siapa bisa bantu", "body double, mentor")}{box(130)}</div>
    </div>
    <div style="margin-top:14px">{h2("Catatan & ide")}{box(205)}</div>'''
    return wrap(n, "fokus", inner)

@page("ideas", "fokus", "Parkir ide")
def p_ideas(n):
    card = f'''<div class="idc"><div class="lbl">Ide</div><div class="fl"></div><div class="fl"></div>
      <div class="idf"><span>Lihat lagi tgl ______</span><span>{CB} coba</span><span>{CB} lepas</span></div></div>'''
    inner = header("Parkir ide", "Ide baru muncul saat sedang fokus? Parkir di sini, lalu kembali kerja. Ide tidak akan hilang.", "Bulan", "red") + f'<div class="g2" style="margin-top:20px;row-gap:14px">{card * 10}</div>'
    return wrap(n, "fokus", inner)

# ---------- DIRI ----------
add_divider("diri")

@page("habits", "diri", "Tracker kebiasaan")
def p_habits(n):
    nums = "".join(f'<span class="{"wk" if d % 7 == 0 else ""}">{d}</span>' for d in range(1, 32))
    row = '<div class="hrow"><div class="hn"></div><div class="hb">' + "".join('<span class="hcb"></span>' for _ in range(31)) + "</div></div>"
    weeks = "".join(f'<div>{h2(f"Minggu {i}", "apa yang berjalan baik")}{box(136)}</div>' for i in range(1, 5))
    inner = header("Tracker kebiasaan", "Mulai dengan 3 kebiasaan. Tambah lagi kalau sudah terasa ringan.", "Rekor beruntun", "purple") + f'''
    <div class="obh" style="margin-top:16px"><div style="width:230px">{field("Bulan")}</div><div style="flex:1;margin-left:22px">{field("Hadiah kalau 7 hari beruntun")}</div></div>
    <div style="margin-top:16px">{h2("Centang setiap hari")}<div class="hhead"><div class="hn lbl">Kebiasaan</div><div class="hb nums">{nums}</div></div>{row * 11}</div>
    <div class="g2" style="margin-top:16px;row-gap:12px">{weeks}</div>'''
    return wrap(n, "diri", inner)

@page("mood", "diri", "Mood & energi")
def p_mood(n):
    legend = [("#e3241f", "Berat"), ("#f39a2c", "Kurang"), ("#f2cf3c", "Biasa"), ("#3fbf6b", "Baik"), ("#2a4ec2", "Hebat")]
    lg = "".join(f'<span class="lg"><i style="background:{c}"></i>{t}</span>' for c, t in legend)
    cols = [("Tgl", "34px", "center"), ("Mood", "118px", "center"), ("Energi", "118px", "center"), ("Fokus", "118px", "center"), ("Pemicu / catatan singkat", "auto", "left")]
    d5 = dots(5, 11, 6)
    pre = [[str(i), d5, d5, d5, ""] for i in range(1, 32)]
    inner = header("Mood & energi", "Warnai 1 titik per kolom setiap malam. Setelah sebulan, polanya akan terlihat.", "Bulan", "purple") + f'''
    <div class="legend" style="margin-top:14px">{lg}<span class="lbl" style="margin-left:auto">1 = rendah · 5 = tinggi</span></div>
    <div style="margin-top:8px">{table(cols, 31, 26, pre)}</div>'''
    return wrap(n, "diri", inner)

@page("meds", "diri", "Obat & tidur")
def p_meds(n):
    mcols = [("Obat / suplemen", "auto", "left"), ("Dosis", "90px", "left"), ("Jam minum", "90px", "left"), ("Catatan / efek", "200px", "left")]
    cols = [("Tgl", "34px", "center"), ("Obat 1", "60px", "center"), ("Obat 2", "60px", "center"), ("Obat 3", "60px", "center"), ("Obat 4", "60px", "center"),
            ("Tidur", "64px", "center"), ("Bangun", "64px", "center"), ("Kualitas tidur", "auto", "center")]
    pre = [[str(i), CB, CB, CB, CB, "", "", dots(5, 10, 5)] for i in range(1, 32)]
    inner = header("Obat & tidur", "Pasang alarm minum obat. Centang langsung setelah minum supaya tidak dobel.", "Bulan", "purple") + f'''
    <div style="margin-top:16px">{table(mcols, 4, 28)}</div>
    <div style="margin-top:14px">{table(cols, 31, 21.4, pre)}</div>'''
    return wrap(n, "diri", inner)

@page("routine", "diri", "Rutinitas pagi & malam")
def p_routine(n):
    def col(t, items, c):
        cols = [("✓", "30px", "center"), ("Langkah", "auto", "left"), ("Menit", "54px", "center")]
        pre = [[CB, a, b] for a, b in items] + [[CB, "", ""] for _ in range(13 - len(items))]
        return f'<div><div class="rh" style="background:{grad(c)}">{icon("sun" if c=="red" else "moon", 22)}<b>{t}</b></div>{table(cols, 13, 34, pre)}<div class="obh" style="margin-top:8px"><div class="lbl" style="flex:1">Total waktu</div><div class="fl" style="width:80px"></div></div></div>'
    pagi = [("Minum segelas air", "1"), ("Minum obat", "1"), ("Cuci muka & sikat gigi", "5"), ("Ganti baju", "5"), ("Sarapan", "15"), ("Buka halaman Harian, isi 3 wajib", "5"), ("Ambil kunci, dompet, HP dari launch pad", "2")]
    malam = [("Matikan notifikasi / mode tidur", "1"), ("Rapikan meja 5 menit", "5"), ("Siapkan baju & tas besok", "5"), ("Taruh barang penting di launch pad", "2"), ("Cek jadwal besok", "3"), ("Sikat gigi & skincare", "10"), ("HP jauh dari kasur, baca / rileks", "15")]
    inner = header("Rutinitas", "Rutinitas = lebih sedikit keputusan. Urutan sama setiap hari, otak tidak perlu berpikir.", "Mulai berlaku", "purple") + f'''
    <div class="g2" style="margin-top:18px">{col("Pagi", pagi, "red")}{col("Malam", malam, "blue")}</div>
    <div class="g2" style="margin-top:16px">
      <div>{h2("Launch pad-ku", "1 tempat tetap untuk kunci, dompet, HP")}{box(240)}</div>
      <div>{h2("Kalau rutinitas berantakan", "versi minimal 3 langkah")}{checks(3, 36)}<div style="height:12px"></div>{h2("Hadiah kalau rutin 5 hari")}{box(98)}</div>
    </div>'''
    return wrap(n, "diri", inner)

@page("sos", "diri", "Kit SOS & perawatan diri")
def p_sos(n):
    steps = [("Berhenti.", "Taruh semua. Tarik napas 4 detik, tahan 4, buang 6. Ulangi 3×."),
             ("Cek badan.", "Lapar? Haus? Lelah? Terlalu bising? Penuhi itu dulu."),
             ("Tuang isi kepala.", "Tulis semuanya di Brain dump. Tidak perlu rapi."),
             ("Pilih SATU hal terkecil.", "Yang bisa selesai dalam 5 menit."),
             ("Timer 10 menit.", "Setelah itu boleh berhenti. Apa pun hasilnya, itu sudah cukup.")]
    st = "".join(f'<div class="step"><b>{i}</b><div><strong>{a}</strong> {b}</div></div>' for i, (a, b) in enumerate(steps, 1))
    def menu(t, ex):
        return f'<div>{h2(t)}{checks(5, 32, ex)}</div>'
    inner = header("Kit SOS", "Untuk hari yang terasa terlalu banyak. Ikuti pelan-pelan, satu per satu.", "Aku aman & aku bisa", "purple") + f'''
    <div class="sosbox" style="margin-top:18px">{st}</div>
    <div class="g3" style="margin-top:16px">
      {menu("Perawatan 5 menit", ["Peregangan", "Minum teh hangat"])}
      {menu("Perawatan 15 menit", ["Mandi air hangat", "Jalan di luar"])}
      {menu("Perawatan 1 jam", ["Tidur siang", "Hobi tanpa target"])}
    </div>
    <div class="g2" style="margin-top:16px">
      <div>{h2("Orang yang bisa kuhubungi")}{lines(8, 30)}</div>
      <div>{h2("Kalimat untuk diriku sendiri")}{box(240, '<div class="quote">“Aku tidak malas. Otakku bekerja dengan cara berbeda, dan itu tidak apa-apa.”</div>')}</div>
    </div>'''
    return wrap(n, "diri", inner)

@page("wins", "diri", "Menang kecil")
def p_wins(n):
    def colw(a, b):
        return "".join(f'<div class="wn"><b>{i}</b><span></span></div>' for i in range(a, b + 1))
    inner = header("Menang kecil", "Bangun tepat waktu, balas satu email, minum obat: semuanya dihitung.", "Total bulan ini", "purple") + f'''
    <div class="g2" style="margin-top:18px">
      <div>{colw(1, 16)}</div><div>{colw(17, 31)}<div class="wn"><b>★</b><span></span></div></div>
    </div>
    <div class="g2" style="margin-top:16px">
      <div>{h2("Yang kusyukuri bulan ini")}{box(215)}</div>
      <div>{h2("Aku bangga karena…")}{box(215)}</div>
    </div>'''
    return wrap(n, "diri", inner)

# ---------- RUMAH & UANG ----------
add_divider("rumah")

@page("budget", "rumah", "Anggaran bulanan")
def p_budget(n):
    c3 = [("Pos", "auto", "left"), ("Rencana", "92px", "right"), ("Aktual", "92px", "right")]
    fixed = [["Sewa / cicilan", "", ""], ["Listrik", "", ""], ["Air", "", ""], ["Internet & pulsa", "", ""], ["Transportasi", "", ""], ["Asuransi / BPJS", "", ""], ["Langganan", "", ""], ["", "", ""]]
    var = [["Makan & belanja dapur", "", ""], ["Jajan / ngopi", "", ""], ["Kesehatan & obat", "", ""], ["Hiburan", "", ""], ["Jajan bebas (tanpa rasa bersalah)", "", ""], ["", "", ""]]
    inc = [["Gaji", "", ""], ["Sampingan", "", ""], ["", "", ""]]
    sav = [["Dana darurat", "", ""], ["Tabungan tujuan", "", ""], ["", "", ""]]
    summ = '<div class="sum"><div><span>Masuk</span><i></i></div><div><span>Keluar</span><i></i></div><div><span>Sisa</span><i></i></div></div>'
    inner = header("Anggaran bulanan", "Rencanakan di awal bulan, cocokkan di akhir bulan. Angka bulat saja sudah cukup.", "Bulan", "green") + f'''
    <div class="g2" style="margin-top:18px">
      <div>{h2("Pemasukan")}{table(c3, 3, 30, inc)}<div style="height:14px"></div>{h2("Pengeluaran tetap")}{table(c3, 8, 30, fixed)}</div>
      <div>{h2("Pengeluaran berubah")}{table(c3, 6, 30, var)}<div style="height:14px"></div>{h2("Tabungan")}{table(c3, 3, 30, sav)}
        <div style="height:14px"></div>{h2("Ringkasan")}{summ}</div>
    </div>
    <div style="margin-top:16px">{h2("Catatan bulan ini", "apa yang perlu dikurangi / ditambah?")}{box(250)}</div>'''
    return wrap(n, "rumah", inner)

@page("spend", "rumah", "Catatan pengeluaran")
def p_spend(n):
    cols = [("Tgl", "44px", "center"), ("Untuk apa", "auto", "left"), ("Kategori", "120px", "left"), ("Jumlah", "100px", "right"), ("Perlu / ingin", "84px", "center")]
    pre = [["", "", "", "", '<span class="pi">P</span><span class="pi">I</span>'] for _ in range(29)]
    inner = header("Catatan pengeluaran", "Catat setiap hari, 2 menit sebelum tidur. Lingkari P (perlu) atau I (ingin).", "Bulan", "green") + f'''
    <div style="margin-top:18px">{table(cols, 29, 26.5, pre)}</div>
    <div class="obh" style="margin-top:12px"><div style="flex:1">{field("Total halaman ini")}</div><div style="flex:1;margin-left:22px">{field("Total ‘ingin’ (I)")}</div></div>'''
    return wrap(n, "rumah", inner)

@page("wait48", "rumah", "Tunggu 48 jam & langganan")
def p_wait(n):
    c1 = [("Barang yang ingin dibeli", "auto", "left"), ("Harga", "90px", "right"), ("Ditulis tgl", "80px", "center"), ("Setelah 48 jam masih mau?", "150px", "center")]
    p1 = [["", "", "", '<span class="pi">Ya</span><span class="pi">Tidak</span>'] for _ in range(10)]
    c2 = [("Langganan", "auto", "left"), ("Biaya", "90px", "right"), ("Tgl tagih", "76px", "center"), ("Masih dipakai?", "92px", "center"), ("Batalkan", "70px", "center")]
    p2 = [["", "", "", CB, CB] for _ in range(9)]
    inner = header("Tunggu 48 jam", "Impulsif itu wajar di otak ADHD. Beri jeda 2 hari sebelum checkout.", "Uang yang berhasil dihemat", "green") + f'''
    <div style="margin-top:18px">{h2("Daftar tunggu 48 jam")}{table(c1, 10, 32, p1)}</div>
    <div style="margin-top:18px">{h2("Langganan & tagihan otomatis", "cek tiap awal bulan")}{table(c2, 9, 32, p2)}</div>
    <div class="tip" style="margin-top:14px"><div class="tk">Tip</div>Hapus kartu yang tersimpan di aplikasi belanja. Satu langkah tambahan saat checkout sudah cukup untuk mengerem belanja impulsif.</div>'''
    return wrap(n, "rumah", inner)

@page("bills", "rumah", "Tagihan setahun")
def p_bills(n):
    m = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]
    cols = [("Tagihan", "auto", "left"), ("Jatuh tempo", "70px", "center"), ("Jumlah", "80px", "right")] + [(x, "26px", "center") for x in m]
    pre = [["", "", ""] + [CB] * 12 for _ in range(18)]
    inner = header("Tagihan setahun", "Centang tiap bulan setelah dibayar. Pasang pengingat 3 hari sebelum jatuh tempo.", "Tahun", "green") + f'''
    <div style="margin-top:18px">{table(cols, 18, 36, pre)}</div>
    <div style="margin-top:16px">{h2("Pengingat yang sudah kupasang", "di HP / kalender")}{checks(4, 30)}</div>'''
    return wrap(n, "rumah", inner)

@page("meals", "rumah", "Rencana makan")
def p_meals(n):
    days = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
    cols = [("Hari", "44px", "center"), ("Pagi", "auto", "left"), ("Siang", "auto", "left"), ("Malam", "auto", "left"), ("Camilan", "90px", "left")]
    pre = [[d, "", "", "", ""] for d in days]
    groups = ["Sayur & buah", "Protein", "Bumbu & dapur", "Lainnya"]
    shop = "".join(f'<div>{h2(g)}{checks(5, 27)}</div>' for g in groups)
    inner = header("Rencana makan", "Rencanakan sekali seminggu = tidak bingung ‘makan apa’ tiap hari.", "Minggu", "green") + f'''
    <div style="margin-top:18px">{table(cols, 7, 46, pre)}</div>
    <div style="margin-top:16px">{h2("Daftar belanja")}<div class="g2" style="row-gap:10px">{shop}</div></div>
    <div style="margin-top:14px">{h2("Makanan praktis untuk hari energi rendah", "stok di rumah")}{lines(3, 28)}</div>'''
    return wrap(n, "rumah", inner)

@page("clean", "rumah", "Bersih 15 menit")
def p_clean(n):
    daily = ["Cuci piring / isi rak", "Lap meja & kompor", "Kembalikan 5 barang ke tempatnya", "Buang sampah", "Cek cucian"]
    zones = [("Senin", "Dapur"), ("Selasa", "Kamar mandi"), ("Rabu", "Kamar tidur"), ("Kamis", "Ruang tamu"), ("Jumat", "Cucian & lipat baju"), ("Sabtu", "Zona bebas / belanja"), ("Minggu", "Istirahat")]
    cols = [("Hari", "62px", "left"), ("Zona", "136px", "left"), ("Tugas 15 menit", "auto", "left"), ("M1", "30px", "center"), ("M2", "30px", "center"), ("M3", "30px", "center"), ("M4", "30px", "center")]
    pre = [[a, f"<b>{b}</b>", "", CB, CB, CB, CB] for a, b in zones]
    inner = header("Bersih 15 menit", "Bukan bersih total. Cukup 15 menit, pakai timer & musik, lalu berhenti.", "Bulan", "green") + f'''
    <div class="g2" style="margin-top:18px">
      <div>{h2("Setiap hari", "± 15 menit")}{checks(5, 34, daily)}</div>
      <div>{h2("Kotak serba-ada", "‘doom box’")}{box(170, '<div class="quote" style="font-size:12px;font-style:normal;color:#555">Saat buru-buru, masukkan barang berantakan ke 1 kotak. Sortir isinya 1× seminggu, maksimal 10 menit.</div>')}</div>
    </div>
    <div style="margin-top:16px">{h2("Jadwal zona mingguan", "centang tiap minggu")}{table(cols, 7, 54, pre)}</div>
    <div style="margin-top:14px">{h2("Pekerjaan besar bulan ini", "pecah di halaman Pecah tugas")}{checks(5, 30)}</div>'''
    return wrap(n, "rumah", inner)

# ---------- CATATAN ----------
add_divider("catatan")

@page("notes", "catatan", "Catatan")
def p_notes(n):
    inner = header("Catatan", "Untuk rapat, kuliah, telepon, atau apa saja.", "Judul", "gold") + f'<div style="margin-top:20px">{lines(26, 33)}</div>'
    return wrap(n, "catatan", inner)

@page("dots", "catatan", "Dot grid")
def p_dots(n):
    inner = header("Dot grid", "Untuk mind map, sketsa dan tracker buatanmu sendiri.", "Judul", "gold") + '<div class="dotgrid"></div>'
    return wrap(n, "catatan", inner)

# ---------- STICKERS ----------
STK = {}
def S(key, text, color, ic=None, kind="pill"):
    STK[key] = dict(key=key, text=text, color=color, icon=ic, kind=kind)

S("selesai", "SELESAI!", "red", "check"); S("kamubisa", "Kamu bisa!", "blue", "sparkle"); S("langkah", "Satu langkah dulu", "purple", "check")
S("harini", "Hari ini cukup", "purple", "heart"); S("istirahat", "Istirahat dulu", "blue", "moon"); S("penting", "PENTING", "red", "bolt")
S("deadline", "Deadline!", "red", "clock"); S("air", "Minum air", "blue", "drop"); S("obat", "Obat sudah", "green", "pill")
S("fokus", "Mode fokus", "red", "flame"); S("hyper", "Hyperfocus", "purple", "bolt"); S("body", "Body double", "green", "heart")
S("lupa", "Jangan lupa", "gold", "bell"); S("bangga", "Bangga sama diriku", "gold", "star"); S("menang", "Menang kecil", "green", "star")
S("tagihan", "Bayar tagihan", "green", "coin"); S("hemat", "Hemat!", "green", "coin"); S("ultah", "Ulang tahun", "purple", "sparkle")
S("janji", "Janji temu", "blue", "cal"); S("olahraga", "Olahraga", "green", "bolt"); S("tidur", "Tidur cukup", "purple", "moon")
S("bersih", "Bersih-bersih", "gold", "home"); S("selfcare", "Self-care", "red", "heart"); S("pelan", "Pelan-pelan saja", "blue", "cloud")
S("progres", "Progres > sempurna", "gold", "check"); S("hadiah", "Hadiah!", "red", "star"); S("rapat", "Rapat", "gold", "cal")
S("belanja", "Belanja", "green", "coin"); S("brain", "Brain dump", "blue", "brain"); S("timer", "Pasang timer", "red", "timer")
S("tunda", "Boleh ditunda", "gold", "cloud"); S("mulai", "Mulai 2 menit", "purple", "timer")
# badges
S("e3", "Energi penuh", "green", "bat3", "badge"); S("e2", "Energi sedang", "gold", "bat2", "badge"); S("e1", "Energi habis", "red", "bat1", "badge")
S("cerah", "Cerah", "gold", "sun", "badge"); S("mendung", "Mendung", "blue", "cloud", "badge"); S("lelah", "Lelah", "purple", "moon", "badge")
S("otak", "Otak ramai", "purple", "brain", "badge"); S("wow", "Hebat!", "red", "star", "badge"); S("ok", "Beres", "green", "check", "badge")
S("minum", "Air ✓", "blue", "drop", "badge"); S("obatb", "Obat ✓", "green", "pill", "badge"); S("api", "On fire", "red", "flame", "badge")
# icon dots
for i, (ic, c) in enumerate([("check", "red"), ("check", "blue"), ("check", "green"), ("check", "purple"), ("check", "gold"),
                             ("star", "gold"), ("star", "red"), ("heart", "purple"), ("heart", "red"), ("bolt", "blue"),
                             ("sparkle", "green"), ("flame", "red"), ("drop", "blue"), ("pill", "green"), ("sun", "gold"),
                             ("moon", "purple"), ("bell", "gold"), ("cal", "blue"), ("coin", "green"), ("home", "gold")]):
    S(f"dot{i:02d}", "", c, ic, "dot")
# priority / day tags
for i, (t, c) in enumerate([("Sen", "blue"), ("Sel", "blue"), ("Rab", "blue"), ("Kam", "blue"), ("Jum", "blue"), ("Sab", "purple"), ("Min", "purple"),
                            ("P1", "red"), ("P2", "gold"), ("P3", "green"), ("Hari ini", "red"), ("Besok", "blue"), ("Minggu ini", "purple"), ("Nanti", "gold")]):
    S(f"tag{i:02d}", t, c, None, "tag")

def sticker_html(s, scale=1.0):
    st = f"background:{grad(s['color'])};"
    tr = f' style="zoom:{scale}"' if scale != 1 else ""
    if s["kind"] == "pill":
        ic = icon(s["icon"], 20) if s["icon"] else ""
        return f'<span class="stk"{tr} id="stk-{s["key"]}"><span class="sp" style="{st}">{ic}<b>{s["text"]}</b></span></span>'
    if s["kind"] == "badge":
        return f'<span class="stk"{tr} id="stk-{s["key"]}"><span class="sb" style="{st}">{icon(s["icon"], 34)}<b>{s["text"]}</b></span></span>'
    if s["kind"] == "dot":
        return f'<span class="stk"{tr} id="stk-{s["key"]}"><span class="sd" style="{st}">{icon(s["icon"], 28)}</span></span>'
    return f'<span class="stk"{tr} id="stk-{s["key"]}"><span class="st" style="{st}"><b>{s["text"]}</b></span></span>'

@page("stiker1", "stiker", "Stiker 1 · kata semangat")
def p_stk1(n):
    pills = [s for s in STK.values() if s["kind"] == "pill"]
    inner = header("Stiker", "Laso → salin → tempel di iPad, atau cetak di kertas stiker A4.", "Koleksiku", "gold") + f'<div class="sheet big" style="margin-top:22px">{"".join(sticker_html(s) for s in pills)}</div>'
    return wrap(n, "stiker", inner)

@page("stiker2", "stiker", "Stiker 2 · energi, mood & ikon")
def p_stk2(n):
    b = [s for s in STK.values() if s["kind"] == "badge"]
    d = [s for s in STK.values() if s["kind"] == "dot"]
    t = [s for s in STK.values() if s["kind"] == "tag"]
    inner = header("Stiker", "Energi, mood, penanda hari & prioritas, dan ikon kecil untuk centang.", "Favoritku", "gold") + f'''
    <div class="h2" style="margin-top:22px">Energi & mood</div><div class="sheet">{"".join(sticker_html(s) for s in b)}</div>
    <div class="h2" style="margin-top:20px">Penanda hari & prioritas</div><div class="sheet">{"".join(sticker_html(s) for s in t)}</div>
    <div class="h2" style="margin-top:20px">Ikon kecil</div><div class="sheet">{"".join(sticker_html(s) for s in d)}</div>'''
    return wrap(n, "stiker", inner)

# ---------- reorder: dividers were appended in place; ensure order ----------
ORDER = ["cover", "toc", "howto", "brain", "dopamin",
         "div-rencana", "year", "month", "week", "day", "dump", "reset",
         "div-fokus", "breakdown", "matrix", "session", "goals", "project", "ideas",
         "div-diri", "habits", "mood", "meds", "routine", "sos", "wins",
         "div-rumah", "budget", "spend", "wait48", "bills", "meals", "clean",
         "div-catatan", "notes", "dots", "stiker1", "stiker2"]
_by = {p[0]: p for p in PAGES}
assert set(_by) == set(ORDER), set(_by) ^ set(ORDER)
PAGES[:] = [_by[k] for k in ORDER]

CSS = open(os.path.join(HERE, "style.css")).read()

def build():
    body = "\n".join(fn(i) for i, (k, s, t, fn) in enumerate(PAGES, 1))
    html = f"<!DOCTYPE html><html lang='id'><head><meta charset='utf-8'><title>Fokus — Planner ADHD</title><style>{font_face()}\n{CSS}</style></head><body>{body}</body></html>"
    open(os.path.join(HERE, "planner.html"), "w").write(html)
    stk = "".join(f'<div class="cell">{sticker_html(s, 1)}</div>' for s in STK.values())
    sh = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{font_face()}\n{CSS}\nbody{{background:transparent}} .cell{{display:inline-block;padding:10px}}</style></head><body>{stk}</body></html>"
    open(os.path.join(HERE, "stickers.html"), "w").write(sh)
    print(len(PAGES), "halaman,", len(STK), "stiker")

if __name__ == "__main__":
    build()
