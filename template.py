# Gabarit HTML du portfolio (design « éditorial », inspiré de mhd-almouchafaou.online).
# Chargé par build.py, qui définit les données (T, PROJ, SERV, SK, EXP, PATH, MAIL…).

T.update(
 about=("À propos","About"), work=("Projets","Work"), stack=("Stack","Stack"),
 hero_a=("Full Stack","Full Stack"), hero_b=("Developer.","Developer."),
 scroll=("Défiler","Scroll"),
 # *mot* = italique serif
 about_txt=("Je suis développeur *full stack.* Formé dans deux écoles d'ingénieurs : *Polytechnique de Dakar* et *Polytechnique de Sfax.* Je conçois et développe des solutions logicielles de bout en bout, qui transforment les besoins métier en produits *fiables* et *évolutifs.*",
            "I'm a *full stack* developer. Trained at two engineering schools: *Polytechnique Dakar* and *Polytechnique Sfax.* I design and develop end-to-end software solutions that turn business requirements into *reliable,* *scalable* products."),
 sel_a=("Projets","Selected"), sel_b=("réalisés.","projects."),
 exp_a=("Mon","My"), exp_b=("expérience.","experience."),
 do_a=("Ce que je fais,","What I do,"), do_b=("de bout en bout.","end to end."),
 st_a=("Les technologies que je","The technologies I"), st_b=("maîtrise.","master."),
 bg_a=("Mon","My"), bg_b=("parcours.","background."),
 ct_a=("Un projet en tête ?","Got a project in mind?"), ct_b=("Construisons-le.","Let's build it."),
 together=("Travaillons ensemble","Let's work together"),
 tools=("outils","tools"), top=("Haut de page","Back to top"), mycv=("Mon CV","My CV"))


def page(i):
    t = lambda k: e(T[k][i], quote=False)
    x = lambda p: e(p[i], quote=False)
    loc = lambda v: v if isinstance(v, str) else v[i]
    chips = lambda v: "".join(f"<span>{k}</span>" for k in loc(v).split(", "))
    label = lambda n, k: f'<p class="label">({n:02d}) — {t(k)}</p>'

    def head2(a, b):
        return f'<h2 class="headline">{t(a)} <em>{t(b)}</em></h2>'

    def words(s):
        # *texte* (un ou plusieurs mots) = italique serif
        out, it = [], False
        for w in e(s, quote=False).split():
            start = w.startswith("*")
            w = w.lstrip("*")
            end = w.endswith("*")
            w = w.rstrip("*")
            it = it or start
            out.append(f'<span class="w"><em>{w}</em></span>' if it else f'<span class="w">{w}</span>')
            if end:
                it = False
        return " ".join(out)

    def proj(n, p):
        img, name, typ, d, tags, url, lab, ind, repo = p
        bg = f'<img src="images/{img}.webp" alt="" loading="lazy">' if img else '<b class="ph">Univ<i>Stage</i></b>'
        btns = (f'<a class="pill pill--paper" href="{url}" target="_blank" rel="noopener">{t(lab)} <span aria-hidden="true">↗</span></a>' if url else '') + \
               (f'<a class="pill pill--ghost" href="{GH}/{repo}" target="_blank" rel="noopener">{t("code")} <span aria-hidden="true">↗</span></a>' if repo else '')
        return f'''<article class="pcard" style="--i:{n}"><div class="pcard__bg">{bg}</div>
<div class="pcard__top"><span>{n+1:02d} — {x(typ)}</span><span>{x(ind)}</span></div>
<div class="pcard__bot"><div><h3>{e(name)}</h3><p>{x(d)}</p><p class="tags">{x(tags)}</p></div><div class="pcard__act">{btns}</div></div></article>'''

    def job(j):
        per, lieu, poste, ent, logo, d, pts, tech = j
        mark = f'<img src="images/{logo}" alt="{ent}">' if logo else f'<b>{ent}</b>'
        who = e(ent) if logo else ""
        place = "" if x(lieu) == ent else x(lieu)
        sub = " · ".join(s for s in (who, place) if s)
        return f'''<li class="reveal"><div class="when"><span class="date">{x(per)}</span><small>{sub}</small><div class="logo">{mark}</div></div>
<div><h3>{x(poste)}</h3><p>{x(d)}</p><ul>{"".join(f"<li>{e(k, quote=False)}</li>" for k in pts[i])}</ul><div class="chips">{chips(tech)}</div></div></li>'''

    url = SITE + ("fr.html", "")[i]
    ld = json.dumps({"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "inLanguage": ("fr", "en")[i],
        "mainEntity": {"@type": "Person", "name": FULL, "alternateName": NAME, "jobTitle": "Full Stack Developer",
        "url": SITE, "image": SITE + "images/photo.webp", "sameAs": [LI, GH]}}, ensure_ascii=False)
    nav = "".join(f'<a href="#{k}">{t(lab)}</a>' for k, lab in (("about", "about"), ("exp", "exp"), ("projects", "work"), ("skills", "stack"), ("contact", "contact")))
    lang = '<a href="fr.html" lang="fr" %s>FR</a><a href="index.html" lang="en" %s>EN</a>' % (('aria-current="page"', '') if i == 0 else ('', 'aria-current="page"'))
    cv = ("cv/cv-fr.pdf", "cv/cv-en.pdf")[i]
    nlive = sum(1 for p in PROJ if p[5])
    nind = len({p[7][1] for p in PROJ})
    marquee = lambda txt, cls: f'<div class="mq {cls}"><div>{("<span>" + txt + "</span>") * 8}</div></div>'
    return f'''<!doctype html>
<html lang="{("fr","en")[i]}">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{FULL} — Full Stack Developer</title>
<meta name="description" content="{t("desc")}">
<meta name="google-site-verification" content="_fxjzdiZhAwWrMppBwppGEbAckA-fn-e_YZTNWrHevM">
<meta property="og:type" content="website"><meta property="og:title" content="{FULL} — Full Stack Developer"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}images/og.jpg"><meta name="twitter:card" content="summary_large_image"><meta property="og:description" content="{t("desc")}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="fr" href="{SITE}fr.html"><link rel="alternate" hreflang="en" href="{SITE}"><link rel="alternate" hreflang="x-default" href="{SITE}">
<script type="application/ld+json">{ld}</script>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='50' fill='%230d0d0c'/%3E%3Ctext x='50' y='68' font-size='54' font-weight='700' font-family='sans-serif' text-anchor='middle' fill='%23f5f3ee'%3EM%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://api.fontshare.com" crossorigin><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://api.fontshare.com/v2/css?f[]=clash-display@500,600,700&amp;f[]=general-sans@400,500,600&amp;display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&amp;family=Geist+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<script>(function(d){{d.classList.add("js");try{{d.dataset.theme=localStorage.getItem("mode")||"light"}}catch(e){{d.dataset.theme="light"}}}})(document.documentElement)</script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">{t("skip")}</a>
<header class="top"><div class="top__in">
<a class="brand" href="#main">MEM<i>.</i></a>
<nav id="nav">{nav}</nav>
<div class="top__r">
<div class="lang">{lang}</div>
<button id="theme" type="button" aria-label="{t("theme")}"><span class="to-dark" aria-hidden="true">☾</span><span class="to-light" aria-hidden="true">☀</span></button>
<a class="pill pill--ink cvbtn" href="{cv}" download><span aria-hidden="true">↓</span> {t("mycv")}</a>
<button id="menu" aria-expanded="false" aria-controls="nav">{t("menu")}</button>
</div></div></header>

<main id="main">
<section class="hero">
<p class="label hero__name">{FULL}</p>
<h1><span class="d">{t("hero_a")}</span> <span class="s">{t("hero_b")}</span></h1>
<div class="hero__foot">
<img class="photo" src="images/photo.webp" width="580" height="700" alt="{NAME}">
<p class="lead">{t("h1")}</p>
<p class="acts"><a class="pill pill--ink" href="#projects">{t("see")} <span aria-hidden="true">→</span></a><a class="pill pill--line" href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a><a class="pill pill--line" href="{GH}" target="_blank" rel="noopener">GitHub ↗</a><a class="pill pill--line" href="mailto:{MAIL}">E-mail</a></p>
</div>
<a class="scroll" href="#about">{t("scroll")} <span aria-hidden="true">→</span></a>
</section>

<section id="about" class="about">
{label(1, "about")}
<p class="big">{words(T["about_txt"][i])}</p>
<dl class="stats"><div><dd data-n="{len(PROJ)}">{len(PROJ)}</dd><dt>{t("s1")}</dt></div><div><dd data-n="{nlive}">{nlive}</dd><dt>{t("s2")}</dt></div><div><dd data-n="{nind}">{nind}</dd><dt>{t("s3")}</dt></div></dl>
</section>

<section id="projects" class="work">
<div class="sec__head">{label(2, "work")}{head2("sel_a", "sel_b")}</div>
<div class="stack">{"".join(proj(n, p) for n, p in enumerate(PROJ))}</div>
</section>

<div class="marquees" aria-hidden="true">{marquee(e(NAME) + " — ", "mq--d")}{marquee("Full Stack — ", "mq--s mq--rev")}</div>

<section id="exp" class="exp">
<div class="sec__head">{label(3, "exp")}{head2("exp_a", "exp_b")}</div>
<ol class="jobs">{"".join(map(job, EXP))}</ol>
</section>

<section id="services" class="serv">
<div class="sec__head">{label(4, "services")}{head2("do_a", "do_b")}</div>
<ol class="srows">{"".join(f'<li class="reveal"><span class="num">{n+1:02d}</span><h3>{x(a)}</h3><p>{x(b)}</p></li>' for n, (a, b) in enumerate(SERV))}</ol>
</section>

<section id="skills" class="skills">
<div class="sec__head">{label(5, "stack")}{head2("st_a", "st_b")}</div>
<div class="tech">{"".join(f'<div class="reveal"><div class="tech__h"><h3>{x(a)}</h3><span>{len(loc(b).split(", ")):02d}</span></div><div class="chips">{chips(b)}</div></div>' for a, b in SK)}</div>
</section>

<section id="path" class="path">
<div class="sec__head">{label(6, "path")}{head2("bg_a", "bg_b")}</div>
<ol class="prows">{"".join(f'<li class="reveal"><span class="date">{y}</span><h3>{x(a)}</h3><p>{x(b)}</p></li>' for y, a, b in PATH)}</ol>
</section>

<section id="contact" class="contact">
{label(7, "together")}
<h2 class="giant">{words(T["ct_a"][i])} <em>{words(T["ct_b"][i])}</em></h2>
<div class="contact__grid">
<div><a class="mail" href="mailto:{MAIL}">{MAIL} <span aria-hidden="true">↗</span></a>
<p class="cta__txt">{t("ctext")}</p>
<p class="links"><a href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={MAIL}" target="_blank" rel="noopener">{t("gmail")} ↗</a><a href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a><a href="{GH}" target="_blank" rel="noopener">GitHub ↗</a><a href="{cv}" download>{t("cv")} ↓</a></p></div>
<form id="form" data-mail="{MAIL}"><label>{t("name")}<input name="nom" autocomplete="name" required></label><label>{t("msg")}<textarea name="message" rows="4" required></textarea></label><button class="pill pill--ink">{t("send")} <span aria-hidden="true">→</span></button></form>
</div>
</section>
</main>
<footer class="foot"><span>© <span id="year">2026</span> {FULL}</span><span>Full Stack Developer</span><a href="#main">{t("top")} ↑</a></footer>
<script src="script.js"></script>
</body></html>
'''
