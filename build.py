#!/usr/bin/env python3
"""Génère index.html (anglais, par défaut) et fr.html (français). Modifier ici puis : python3 build.py"""
from html import escape as e
import os, json
os.chdir(os.path.dirname(os.path.abspath(__file__)))
MAIL = "moustaphamm2000@gmail.com"
LI = "https://www.linkedin.com/in/mohamed-el-moustapha-mohamed-el-maouloud"
NAME = "Mohamed El Moustapha"
SITE = "https://moustapha2230.github.io/"
GH = "https://github.com/Moustapha2230"
FULL = "Mohamed El Moustapha Mohamed El Maouloud"
# chaque texte = (français, anglais)
T = dict(
 desc=("Portfolio de "+FULL+", full stack developer : sites et applications web.", "Portfolio of "+FULL+", full stack developer: websites and web applications."),
 gmail=("Écrire avec Gmail","Write with Gmail"), exp=("Expérience","Experience"), etitle=("Expérience","Experience"),
 projects=("Projets","Projects"), services=("Services","Services"), skills=("Compétences","Skills"), path=("Parcours","Background"), contact=("Contact","Contact"), menu=("Menu","Menu"),
 h1=("Je conçois et développe des solutions logicielles de bout en bout, qui transforment les besoins métier en produits fiables et évolutifs.","I design and develop end-to-end software solutions that turn business requirements into reliable, scalable products."),
 lead=("Formé dans deux écoles d'ingénieurs : l'École Supérieure Polytechnique de Dakar et Polytechnique des Sciences Avancées de Sfax.","Trained at two engineering schools: École Supérieure Polytechnique de Dakar and Polytechnique des Sciences Avancées de Sfax."),
 cv=("Télécharger mon CV","Download my CV"), code=("Voir sur GitHub","View on GitHub"), demo=("Voir la démo","Live demo"),
 see=("Voir les projets","View projects"), write=("Me contacter","Get in touch"),
 visit=("Voir le site","Visit site"), open=("Ouvrir l'application","Open the app"),
 ptitle=("Projets réalisés","Selected projects"), stitle=("Ce que je fais","What I do"), ktitle=("Compétences","Skills"), ttitle=("Parcours","Background"),
 ctitle=("Construisons quelque chose d'","Let's build something "), chigh=("utile","useful"),
 s1=("projets réalisés","projects built"), s2=("projets accessibles en ligne","projects live online"), s3=("secteurs d'activité","industries"), ind=("Secteur","Industry"), light=("Mode clair","Light mode"), dark=("Mode sombre","Dark mode"), theme=("Changer de thème","Toggle theme"),
 ctext=("Un projet de site ou d'application ? Parlez-moi de votre idée.","Planning a website or an application? Tell me about your idea."),
 name=("Nom","Name"), msg=("Message","Message"), send=("Préparer l'e-mail","Prepare the email"), skip=("Aller au contenu","Skip to content"))
PROJ = [
 ("campuspro","Campus Pro",("Gestion scolaire","School management"),
  ("Plateforme utilisée par plusieurs écoles de Nouakchott pour gérer les étudiants, les enseignants et les finances, avec des rôles et permissions.","Platform used by several schools in Nouakchott to manage students, teachers and finances, with roles and permissions."),
  ("Étudiants · Enseignants · Finances","Students · Teachers · Finances"),"https://www.campusproapp.com/connexion","open",('Éducation / EdTech', 'Education / EdTech'),None),
 ("maleck","Maleck Parfums",("E-commerce","E-commerce"),
  ("Boutique en ligne d'une marque de parfums en Mauritanie : commande, paiement à la livraison, contact WhatsApp et espace d'administration.","Online store for a perfume brand in Mauritania: ordering, cash on delivery, WhatsApp contact and an admin area."),
  ("JavaScript · Supabase · Cloudflare","JavaScript · Supabase · Cloudflare"),"https://maleckparfums.shop","visit",('E-commerce / Parfumerie', 'E-commerce / Fragrance'),"maleck-parfums"),
 ("supmanagement","Sup'Management Mauritanie",("Site institutionnel","Institutional website"),
  ("Site officiel de l'université : formations, admissions, candidature en ligne et actualités.","The university's official website: programmes, admissions, online applications and news."),
  ("Laravel 13 · Filament · Tailwind · SEO","Laravel 13 · Filament · Tailwind · SEO"),"https://supmanagement-mauritanie.com","visit",('Enseignement supérieur', 'Higher Education'),"supmanagement-mauritanie"),
 ("salati","Salati — صلاتي",("Application web, en binôme","Web app, built in a pair"),
  ("Horaires de prière via l'API AlAdhan avec repli hors ligne, Qibla, Tasbih et recherche de villes.","Prayer times through the AlAdhan API with offline fallback, Qibla, Tasbih and city search."),
  ("Angular 19 · TypeScript · PWA","Angular 19 · TypeScript · PWA"),"https://moustapha2230.github.io/salati/","demo",('Application religieuse', 'Faith & Lifestyle'),"salati"),
 ("univstage","UnivStage",("Plateforme de gestion des stages","Internship management platform"),
  ("Plateforme qui réunit étudiants, entreprises et enseignants : recherche d'offres avec filtres, candidatures avec CV, favoris, notifications, messagerie, dépôt et notation des rapports, et administration avec statistiques et export CSV.","A platform connecting students, companies and teachers: filtered job search, applications with CV upload, favourites, notifications, messaging, report submission and grading, plus an admin area with statistics and CSV export."),
  ("Laravel 10 · MySQL · Bootstrap 5 · Responsive","Laravel 10 · MySQL · Bootstrap 5 · Responsive"),None,None,('Enseignement supérieur', 'Higher Education'),"univstage")]
SERV = [(("Sites web","Websites"),("Vitrines et sites institutionnels, adaptés au mobile et au référencement.","Showcase and institutional sites, mobile-friendly and SEO-ready.")),
 (("E-commerce","E-commerce"),("Catalogue, commandes et espace d'administration.","Catalogue, orders and an admin area.")),
 (("Applications et PWA","Apps and PWAs"),("Applications installables, utilisables hors ligne.","Installable applications that work offline.")),
 (("API et back-end","APIs and back end"),("API REST, bases de données, authentification et intégrations.","REST APIs, databases, authentication and integrations.")),
 (("Outils de gestion","Management tools"),("Suivi des clients, des ventes et des stocks.","Tracking of customers, sales and inventory.")),
 (("Mise en ligne","Deployment"),("Hébergement, domaines, sauvegardes et maintenance.","Hosting, domains, backups and maintenance."))]
SK = [(("Front-end","Front end"),"HTML5, CSS3, JavaScript, TypeScript, Angular, React, Blade, Sass, Responsive design"),
 (("Back-end","Back end"),"PHP, Laravel, Node.js, Python, REST API, MVC"),
 (("Mobile","Mobile"),"Flutter, React Native, PWA"),
 (("ERP et CRM","ERP & CRM"),(("Odoo, Modules Python, CRM sur mesure"),("Odoo, Python modules, Custom CRM"))),
 (("Bases de données","Databases"),"SQL, MySQL, PostgreSQL, MongoDB, Supabase, Firebase"),
 (("Infrastructure et outils","Infrastructure & tools"),"Linux, Bash, Git, Docker, IT infrastructure"),
 (("Méthodes","Methods"),"Agile, Scrum, SEO, PWA"),
 (("Savoir-être","Soft skills"),(("Travail en équipe, Communication, Autonomie, Relation client"),("Teamwork, Communication, Autonomy, Client relations")))]
# période, lieu, poste, entreprise, logo, description, points, technologies
EXP = [(("Janv. – juin 2025","Jan – Jun 2025"),("Sfax, Tunisie","Sfax, Tunisia"),("Développeur web, projet de fin d'études","Web Developer, Final-year Project"),"Mega Pixel","megapixel.png",
  ("Réalisation de mon projet de fin d'études de licence au sein de l'entreprise.","Completed my bachelor's final-year project within the company."),
  (("Développement en PHP avec Laravel","Vues avec le moteur de templates Blade","Travail selon la méthode agile Scrum"),("Development in PHP with Laravel","Views built with the Blade templating engine","Agile work following Scrum")),"PHP, Laravel, Blade, Agile, Scrum"),
 (("Mai – juil. 2024","May – Jul 2024"),("Mauritanie","Mauritania"),("Stagiaire infrastructures IT et bases de données","IT Infrastructure & Database Intern"),"BMCI","bmci.png",
  ("Stage à la Banque Mauritanienne pour le Commerce International.","Internship at Banque Mauritanienne pour le Commerce International."),
  (("Découverte des infrastructures informatiques d'une banque","Pratique des bases de données","Travail en équipe au quotidien"),("Exposure to a bank's IT infrastructure","Hands-on practice with databases","Daily teamwork")),(("Infrastructure IT, Bases de données, SQL, Travail en équipe"),("IT infrastructure, Databases, SQL, Teamwork"))),
 (("Déc. 2022 – mai 2023","Dec 2022 – May 2023"),("Freelance","Freelance"),("Développeur web","Web Developer"),"Freelance",None,
  ("Développement de sites e-commerce.","Development of e-commerce websites."),
  (("Conception et développement de boutiques en ligne","Échanges avec les clients et autonomie","Interfaces adaptées au mobile"),("Design and development of online stores","Client communication and autonomy","Mobile-friendly interfaces")),(("E-commerce, HTML5, CSS3, JavaScript, Relation client"),("E-commerce, HTML5, CSS3, JavaScript, Client relations")))]
E1 = ("École Supérieure Polytechnique de Dakar, Université Cheikh Anta Diop",)*2
E2 = ("Polytechnique des Sciences Avancées de Sfax",)*2
PATH = [("2022",("DSTI 1 — Génie informatique","DSTI 1 — Computer Engineering"),E1),
 ("2023",("DSTI 2 — Génie informatique","DSTI 2 — Computer Engineering"),E1),
 ("2024",("Licence en Business Intelligence","Bachelor's degree in Business Intelligence"),E2),
 ("2025",("Cycle d'ingénieur — Génie logiciel","Engineering cycle — Software Engineering"),E2),
 ("2026",("Cycle d'ingénieur — Génie logiciel","Engineering cycle — Software Engineering"),E2)]

def page(i):
    t = lambda k: e(T[k][i], quote=False)
    x = lambda p: e(p[i], quote=False)
    def proj(p):
        img,n,typ,d,tags,url,lab,ind,repo = p
        media = f'<img src="images/{img}.webp" alt="{e(n)}" loading="lazy">' if img else '<b>Univ<i>Stage</i></b>'
        link = (f'<a href="{url}" target="_blank" rel="noopener">{t(lab)} <span aria-hidden="true">↗</span></a>' if url else '') + (f'<a href="{GH}/{repo}" target="_blank" rel="noopener">{t("code")} <span aria-hidden="true">↗</span></a>' if repo else '')
        link = f'<p class="more">{link}</p>' if link else ''
        return f'<article class="card"><div class="shot{"" if img else " shot--text"}">{media}</div><div class="card__b"><p class="kind">{x(typ)}</p><h3>{n}</h3><p class="ind"><span>{t("ind")}</span> {x(ind)}</p><p>{x(d)}</p><p class="tags">{x(tags)}</p>{link}</div></article>'
    url = SITE + ("fr.html", "")[i]
    ld = json.dumps({"@context": "https://schema.org", "@type": "ProfilePage", "url": url, "inLanguage": ("fr", "en")[i],
        "mainEntity": {"@type": "Person", "name": FULL, "alternateName": NAME, "jobTitle": "Full Stack Developer",
        "url": SITE, "image": SITE + "images/photo.webp", "sameAs": [LI, GH]}}, ensure_ascii=False)
    loc = lambda v: v if isinstance(v, str) else v[i]
    chips = lambda v: "".join(f"<span>{k}</span>" for k in loc(v).split(", "))
    def job(j):
        per,lieu,poste,ent,logo,d,pts,tech = j
        mark = f'<img src="images/{logo}" alt="{ent}">' if logo else f'<b>{ent}</b>'
        place = "" if x(lieu) == ent else f"<small>{x(lieu)}</small>"
        return f'<li><div class="when"><span>{x(per)}</span>{place}<div class="logo">{mark}</div></div><div><h3>{x(poste)}</h3><p>{x(d)}</p><ul>{"".join(f"<li>{e(k, quote=False)}</li>" for k in pts[i])}</ul><div class="chips">{chips(tech)}</div></div></li>'
    nav = "".join(f'<a href="#{k}">{t(k)}</a>' for k in ("exp","projects","skills","path","contact"))
    lang = '<a href="fr.html" lang="fr" %s>FR</a><a href="index.html" lang="en" %s>EN</a>' % (('aria-current="page"','') if i==0 else ('','aria-current="page"'))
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
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='26' fill='%23141513'/%3E%3Ctext x='50' y='70' font-size='56' font-weight='700' font-family='sans-serif' text-anchor='middle' fill='white'%3EM%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
<script>try{{document.documentElement.dataset.theme=localStorage.getItem("mode")||"light"}}catch(e){{document.documentElement.dataset.theme="light"}}</script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">{t("skip")}</a>
<header class="top"><div class="wrap top__in">
<a class="brand" href="#main">{NAME}</a>
<nav id="nav">{nav}</nav>
<div class="lang">{lang}</div>
<button id="theme" type="button"><span class="to-light"><i aria-hidden="true">☀</i> {t("light")}</span><span class="to-dark"><i aria-hidden="true">☾</i> {t("dark")}</span></button>
<button id="menu" aria-expanded="false" aria-controls="nav">{t("menu")}</button>
</div></header>
<main id="main">
<section class="hero wrap"><div><p class="role">Full Stack Developer</p><h1>Mohamed<br>El Moustapha <span>Mohamed El Maouloud</span></h1><p class="lead"><strong>{t("h1")}</strong> {t("lead")}</p>
<p class="acts"><a class="btn" href="#projects">{t("see")}</a><a class="btn btn--line" href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a><a class="btn btn--line" href="https://github.com/Moustapha2230" target="_blank" rel="noopener">GitHub ↗</a><a class="btn btn--line" href="{("cv/cv-fr.pdf","cv/cv-en.pdf")[i]}" download>{t("cv")} ↓</a><a class="btn btn--line" href="mailto:{MAIL}">E-mail</a></p></div>
<img class="photo" src="images/photo.webp" width="580" height="700" alt="{NAME}"></section>
<div class="wrap"><dl class="stats"><div><dd>5</dd><dt>{t("s1")}</dt></div><div><dd>4</dd><dt>{t("s2")}</dt></div><div><dd>{len({p[7][1] for p in PROJ})}</dd><dt>{t("s3")}</dt></div></dl></div>
<div class="tick" aria-hidden="true"><div>{("".join(f"<span>{k}</span>" for k in "Angular,TypeScript,Laravel,PHP,React,Node.js,Flutter,React Native,Supabase,Firebase,Odoo,Python,MySQL,REST API,PWA,Docker,Git".split(",")))*2}</div></div>
<section id="exp" class="wrap"><h2>{t("etitle")}</h2><ol class="rows jobs">{"".join(map(job,EXP))}</ol></section>
<section id="projects" class="wrap"><h2>{t("ptitle")}</h2><div class="grid">{"".join(map(proj,PROJ))}</div></section>
<section id="services" class="wrap"><h2>{t("stitle")}</h2><div class="serv">{"".join(f"<div><h3>{x(a)}</h3><p>{x(b)}</p></div>" for a,b in SERV)}</div></section>
<section id="skills" class="wrap"><h2>{t("ktitle")}</h2><dl class="tech">{"".join(f"<div><dt>{x(a)}</dt><dd>"+chips(b)+"</dd></div>" for a,b in SK)}</dl></section>
<section id="path" class="wrap"><h2>{t("ttitle")}</h2><ol class="rows">{"".join(f"<li><span>{y}</span><div><h3>{x(a)}</h3><p>{x(b)}</p></div></li>" for y,a,b in PATH)}</ol></section>
<section id="contact" class="wrap"><div class="cta"><div><h2>{t("ctitle")}<em>{t("chigh")}</em>.</h2><p>{t("ctext")}</p><p class="links"><a href="mailto:{MAIL}">{MAIL}</a><a href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={MAIL}" target="_blank" rel="noopener">{t("gmail")} ↗</a><a href="{LI}" target="_blank" rel="noopener">LinkedIn ↗</a></p></div>
<form id="form" data-mail="{MAIL}"><label>{t("name")}<input name="nom" autocomplete="name" required></label><label>{t("msg")}<textarea name="message" rows="4" required></textarea></label><button class="btn btn--send">{t("send")}</button></form></div></section>
</main>
<footer class="wrap">© <span id="year">2026</span> {FULL}</footer>
<script src="script.js"></script>
</body></html>
'''
for i, f in enumerate(("fr.html", "index.html")):
    open(f, "w").write(page(i))

open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in ("", "fr.html")) + "</urlset>\n")
