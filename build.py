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

# Gabarit HTML (design éditorial) : textes supplémentaires et fonction page(i)
exec(open("template.py", encoding="utf-8").read())

for i, f in enumerate(("fr.html", "index.html")):
    open(f, "w").write(page(i))

open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
open("sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}{p}</loc></url>" for p in ("", "fr.html")) + "</urlset>\n")
