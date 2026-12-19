"""Erzeugt neuigkeiten.html (DE) und en/whats-new.html (EN) für detox-launcher.com.
Neue Updates oben in ENTRIES ergänzen, dann: python tools/news.py"""
import sys, os, html
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PLAY = "https://play.google.com/store/apps/details?id=com.kevinnovation.detoxlauncher"

ENTRIES = [
  dict(versions="0.11.2 – 0.11.4", big=True,
    de=("19. Dezember 2026", "Klüger suchen, bequemer einstellen", [
        "Die Suche unterscheidet jetzt zwischen App und Frage. Tippst du „Kamera“ und hältst kurz inne, öffnet sich die Kamera. Schreibst du weiter, etwa „Kamera Nachtmodus einstellen“, und tippst auf Enter, suchst du im Web danach.",
        "Alle neun Favoriten bleiben erreichbar, auch bei großer Schrift oder großer Uhr. Was auf der Startseite keinen Platz mehr hat, öffnest du über „+ weitere Favoriten“.",
        "Uhr, Schrift und Farben stellst du mit Blick auf deine echte Startseite ein. Während du einen Regler bewegst, tritt alles andere zurück, damit du die Wirkung sofort siehst.",
        "Die Buchstabenleiste vergrößert beim Ziehen den Buchstaben unter deinem Daumen. Unter Apps & Suche legst du fest, wie hoch die Leiste reicht, damit dein Daumen jeden Buchstaben bequem erreicht.",
        "Die App-Auswahl mit dem Daumen reagiert zuverlässiger, und die große Buchstabenanzeige erscheint wieder dort, wo du sie haben möchtest.",
        "Der Launcher startet spürbar schneller, und Farb- und Größenregler flackern nicht mehr.",
        "Helles Hintergrundbild und weiße Schrift? Dann werden Schrift, Uhr und Statusleiste automatisch dunkel, damit du alles lesen kannst. Deine gewählte Farbe bleibt gespeichert.",
        "Die Einführung ist kürzer und fragt jetzt auch nach deinen Menschen."]),
    en=("December 19, 2026", "Smarter search, easier customizing", [
        "Search now tells apps and questions apart. Type “Camera” and pause briefly to open the camera. Keep typing, like “Camera night mode settings”, and press Enter to search the web instead.",
        "All nine favorites stay within reach, even with large text or a large clock. Anything that doesn't fit on the home screen opens from “+ more favorites”.",
        "Adjust clock, text and colors while looking at your actual home screen. As you move a slider, everything else steps aside so you see the effect right away.",
        "The alphabet bar magnifies the letter under your thumb as you drag. Under Apps & Search, set how high the bar reaches so your thumb gets to every letter comfortably.",
        "Picking an app with your thumb is more reliable, and the large letter indicator appears where you placed it again.",
        "The launcher starts noticeably faster, and color and size sliders no longer flicker.",
        "Bright wallpaper with white text? Text, clock and status bar now turn dark automatically so you can read everything. Your chosen color stays saved.",
        "The introduction is shorter and now also asks about your people."])),
  dict(versions="0.10.6 – 0.11.1", big=True,
    de=("18. Dezember 2026", "Die Startseite direkt anpassen", [
        "Halte die Uhr oder das Datum gedrückt, um Schriftart, Größe und Stärke zu ändern. Die Vorschau zeigt dir sofort, wie es aussieht.",
        "Halte eine freie Stelle gedrückt, um Favoriten, Schrift und Hintergrund zu ändern. Von dort erreichst du auch alle Einstellungen.",
        "Wetter, nächster Termin und Bildschirmzeit stellst du genau dort ein, wo du sie siehst: einfach die Anzeige gedrückt halten.",
        "Die Buchstabenleiste ist ruhiger zu bedienen. Die Buchstaben haben mehr Platz, und kleine Daumenbewegungen springen seltener zum Nachbarbuchstaben.",
        "Beim Wählen einer App scrollt die Liste weiter, solange dein Daumen am unteren Rand bleibt. Ein kurzes Hochziehen pausiert. Beim Loslassen öffnet sich zuverlässig die markierte App."]),
    en=("December 18, 2026", "Customize your home screen in place", [
        "Touch and hold the clock or date to change font, size and weight. The preview shows the result right away.",
        "Touch and hold an empty spot to change your favorites, text style or background. All settings are one tap away from there.",
        "Weather, your next event and screen time are set up right where you see them: just touch and hold.",
        "The alphabet bar is calmer to use. Letters have more room, and small thumb movements are less likely to jump to the next letter.",
        "While picking an app, the list keeps scrolling as long as your thumb rests at the bottom edge. Move up slightly to pause. Lift your thumb to open the highlighted app."])),
  dict(versions="0.10.4 – 0.10.5", big=False,
    de=("17. Dezember 2026", "Neues Icon und eine flüssigere App-Liste", [
        "Neues App-Icon: ein ruhiger Abendhimmel mit untergehender Sonne. Passt jetzt auch zu Designsymbolen.",
        "In der App-Liste bleibt der aktuelle Buchstabe oben stehen, und die Buchstabenleiste zeigt, wo du gerade bist.",
        "Wählst du eine App über die Leiste, folgt die Liste deinem Daumen."]),
    en=("December 17, 2026", "New icon and a smoother app list", [
        "New app icon: a calm evening sky with a setting sun. Now also works with themed icons.",
        "In the app list, the current letter stays pinned at the top and the alphabet bar shows where you are.",
        "When you pick an app from the bar, the list follows your thumb."])),
  dict(versions="0.10.2 – 0.10.3", big=False,
    de=("7.–8. Dezember 2026", "Das Datum wie gewohnt", [
        "Das Datum steht wieder direkt unter der Uhr, groß und gut lesbar wie früher."]),
    en=("December 7–8, 2026", "The date as you know it", [
        "The date sits right below the clock again, large and easy to read as before."])),
  dict(versions="0.10.0 – 0.10.1", big=True,
    de=("30. November 2026", "Neues Design und Fokus auf Knopfdruck", [
        "Neues Design: ruhiger und klarer, mit Farben aus deinem Hintergrundbild.",
        "Fokus auf Knopfdruck: Tippe auf den Mond, und alles außer deinen erlaubten Apps und Favoriten pausiert – von 15 Minuten bis 12 Stunden oder täglich zu festen Zeiten. Ein Ring zählt die Zeit herunter.",
        "Bewusst öffnen: Vor ausgewählten Apps kommt erst ein Atemzug, geöffnet wird durch Halten.",
        "Tageslimit pro App mit sanfter Hürde und ein Rückblick nach langer Nutzung.",
        "Die Suche findet auch Kontakte und bietet die Websuche an.",
        "Bis zu 9 Favoriten, Ausrichtung links, mittig oder rechts, Hintergrund abdunkeln per Regler.",
        "Weniger Akkuverbrauch auf einfachen Geräten."]),
    en=("November 30, 2026", "New design and focus at a tap", [
        "New design: calmer and clearer, with colors from your wallpaper.",
        "Focus at a tap: tap the moon and everything except your allowed apps and favorites pauses – from 15 minutes to 12 hours, or every day at set times. A ring counts down the time.",
        "Open mindfully: selected apps ask for one breath first, then you hold to open.",
        "Daily limit per app with a gentle pause, and a look back after long use.",
        "Search also finds contacts and offers web search.",
        "Up to 9 favorites, left, center or right alignment, and a slider to dim your wallpaper.",
        "Less battery use on budget phones."])),
  dict(versions="0.9.8 – 0.9.13", big=True,
    de=("6.–7. November 2026", "Werbefrei, Bildschirmzeit und deine Menschen", [
        "Detox Launcher ist jetzt komplett werbefrei.",
        "Deine Menschen: bis zu 5 wichtige Kontakte direkt auf der Startseite. Antippen öffnet den Chat in Signal, Telegram, Threema, WhatsApp oder per SMS.",
        "Deine Bildschirmzeit von heute auf der Startseite, dazu eine Statistik mit Wochenübersicht und ein Wochenrückblick am Montag.",
        "Optional: nächster Termin und Wetter unter dem Datum.",
        "Die Suche versteht Tippfehler und Initialen und startet auf Wunsch die Websuche mit der Suchmaschine deiner Wahl.",
        "Eine kurze Einrichtung beim ersten Start hilft dir, deine Favoriten zu wählen."]),
    en=("November 6–7, 2026", "Ad-free, screen time and your people", [
        "Detox Launcher is now completely ad-free.",
        "Your people: up to 5 important contacts right on the home screen. Tap to open the chat in Signal, Telegram, Threema, WhatsApp or SMS.",
        "Today's screen time on the home screen, plus statistics with a weekly overview and a weekly review on Mondays.",
        "Optional: your next event and the weather below the date.",
        "Search understands typos and initials and can start a web search with the search engine of your choice.",
        "A short setup on first launch helps you pick your favorites."])),
  dict(versions="0.9.7", big=False,
    de=("25. Oktober 2026", "Eine flüssigere Buchstabenleiste", [
        "Die Buchstabenleiste reagiert flüssiger: Beim langsamen Scrollen werden keine Buchstaben mehr übersprungen.",
        "Neu in den Einstellungen: App-Icons neben den Namen in der App-Liste."]),
    en=("October 25, 2026", "A smoother alphabet bar", [
        "The alphabet bar feels smoother: slow scrolling no longer skips letters.",
        "New in settings: app icons next to the names in the app list."])),
]

T = {
 'de': dict(lang='de', title='Neuigkeiten · Detox Launcher', h1='Neuigkeiten',
    desc='Was sich in den letzten Updates von Detox Launcher geändert hat.',
    lede='Was sich in den letzten Updates geändert hat. Die neueste Version steht oben.',
    back='← Detox Launcher', home='./', big='Großes Update', ver='Version', vers='Versionen',
    current='Aktuelle Version', play='Bei Google Play laden ↗',
    note='Updates kommen automatisch über Google Play. Fragen oder Wünsche? Schreib mir gern an',
    css='fonts/', fav='favicon.svg', canon='https://detox-launcher.com/neuigkeiten.html',
    other=('English', 'en/whats-new.html', 'en')),
 'en': dict(lang='en', title="What's new · Detox Launcher", h1="What's new",
    desc='What changed in the latest Detox Launcher updates.',
    lede='What changed in the latest updates. The newest version is at the top.',
    back='← Detox Launcher', home='./', big='Big update', ver='Version', vers='Versions',
    current='Current version', play='Get it on Google Play ↗',
    note='Updates arrive automatically through Google Play. Questions or ideas? Write to me at',
    css='../fonts/', fav='../favicon.svg', canon='https://detox-launcher.com/en/whats-new.html',
    other=('Deutsch', '../neuigkeiten.html', 'de')),
}

def page(l):
    t = T[l]; e = html.escape
    items = []
    for i, en in enumerate(ENTRIES):
        date, head, pts = en[l]
        multi = '–' in en['versions']
        badge = f'<span class="badge">{t["big"]}</span>' if en['big'] else ''
        lis = ''.join(f'<li>{e(p)}</li>' for p in pts)
        items.append(f'''  <li class="entry{' big' if en['big'] else ''}{' latest' if i == 0 else ''}">
    <div class="meta"><time>{e(date)}</time><span class="ver">{t['vers'] if multi else t['ver']} {e(en['versions'])}</span>{badge}</div>
    <h2>{e(head)}</h2>
    <ul>{lis}</ul>
  </li>''')
    cur = ENTRIES[0]['versions'].split('–')[-1].strip()
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{t['canon']}">
<link rel="alternate" hreflang="de" href="https://detox-launcher.com/neuigkeiten.html">
<link rel="alternate" hreflang="en" href="https://detox-launcher.com/en/whats-new.html">
<link rel="icon" href="{t['fav']}" type="image/svg+xml">
<meta name="theme-color" content="#0b0f1e">
<style>
@font-face {{ font-family: "Roboto Flex"; font-weight: 100 900; font-display: swap; src: url({t['css']}roboto-flex-latin.woff2) format("woff2"); }}
:root {{ --bg: #0b0f1e; --bg-2: #121830; --fg: #eef0f7; --muted: #98a0b8; --line: #242b46; --accent: #e3a576; --glow: rgba(227,165,118,.16); color-scheme: dark; }}
@media (prefers-color-scheme: light) {{ :root {{ --bg: #eef0f5; --bg-2: #e2e5ee; --fg: #131729; --muted: #575e75; --line: #cfd3e0; --accent: #b4612f; --glow: rgba(180,97,47,.12); color-scheme: light; }} }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--fg); font-family: "Roboto Flex", Roboto, system-ui, sans-serif; font-weight: 350; line-height: 1.6; font-size: 17px; -webkit-font-smoothing: antialiased; }}
main {{ max-width: 720px; margin: 0 auto; padding: 32px max(16px, env(safe-area-inset-left, 0px)) 80px; }}
a {{ color: inherit; }}
.top {{ display: flex; justify-content: space-between; gap: 16px; font-size: 15px; }}
.top a {{ color: var(--muted); text-decoration: none; }}
.top a:hover {{ color: var(--fg); }}
h1 {{ font-weight: 200; font-size: clamp(40px, 8vw, 64px); letter-spacing: -.02em; line-height: 1.05; margin: 40px 0 16px; }}
.lede {{ color: var(--muted); font-size: 19px; font-weight: 300; margin: 0 0 24px; max-width: 36ch; }}
.current {{ display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px; margin-bottom: 56px; font-size: 15px; color: var(--muted); }}
.current b {{ color: var(--fg); font-weight: 600; }}
.current a {{ color: var(--fg); text-decoration: none; border: 1px solid var(--line); border-radius: 999px; padding: 6px 14px; }}
.current a:hover {{ border-color: var(--accent); }}
.timeline {{ list-style: none; margin: 0; padding: 0; position: relative; }}
.timeline::before {{ content: ""; position: absolute; left: 7px; top: 10px; bottom: 10px; width: 2px; background: var(--line); border-radius: 2px; }}
.entry {{ position: relative; padding: 0 0 48px 40px; }}
.entry:last-child {{ padding-bottom: 0; }}
.entry::before {{ content: ""; position: absolute; left: 0; top: 6px; width: 16px; height: 16px; border-radius: 50%; background: var(--bg); border: 2px solid var(--muted); }}
.entry.big::before, .entry.latest::before {{ background: var(--accent); border-color: var(--accent); box-shadow: 0 0 0 6px var(--glow); }}
.meta {{ display: flex; flex-wrap: wrap; align-items: center; gap: 6px 14px; font-size: 14px; color: var(--muted); }}
.meta time {{ color: var(--fg); font-weight: 500; }}
.badge {{ font-size: 12px; letter-spacing: .06em; text-transform: uppercase; color: var(--accent); border: 1px solid var(--accent); border-radius: 999px; padding: 1px 10px; }}
h2 {{ font-weight: 600; font-size: 22px; letter-spacing: -.01em; line-height: 1.25; margin: 8px 0 10px; }}
.entry.big h2 {{ font-size: 26px; }}
ul {{ margin: 0; padding-left: 20px; }}
.entry li {{ color: var(--muted); margin: 6px 0; }}
.entry li::marker {{ color: var(--accent); }}
.note {{ margin-top: 64px; padding-top: 20px; border-top: 1px solid var(--line); font-size: 15px; color: var(--muted); }}
:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 6px; }}
</style>
<script defer src="https://userver.taile574c0.ts.net/script.js" data-website-id="868651f9-d772-4eb3-b1ca-0b34dcb4deab" data-domains="detox-launcher.com"></script>
</head>
<body>
<main>
<div class="top"><a href="{t['home']}">{t['back']}</a><a href="{t['other'][1]}" hreflang="{t['other'][2]}" lang="{t['other'][2]}">{t['other'][0]}</a></div>
<h1>{t['h1']}</h1>
<p class="lede">{e(t['lede'])}</p>
<div class="current"><span>{t['current']}: <b>{cur}</b></span><a data-umami-event="play-store-news" href="{PLAY}" target="_blank" rel="noopener">{t['play']}</a></div>
<ol class="timeline">
{chr(10).join(items)}
</ol>
<p class="note">{t['note']} <a href="mailto:kevin.p4ul@gmail.com">kevin.p4ul@gmail.com</a>.</p>
</main>
</body>
</html>
'''

open(os.path.join(OUT, 'neuigkeiten.html'), 'w', encoding='utf-8', newline='\n').write(page('de'))
open(os.path.join(OUT, 'en', 'whats-new.html'), 'w', encoding='utf-8', newline='\n').write(page('en'))
print('ok')
