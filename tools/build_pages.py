#!/usr/bin/env python3
"""Generate the static sub-pages (privacy, terms, support, guide, attribution) with a shared shell."""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
EFFECTIVE = "16 December 2026"
EMAIL = "codedesigndev@gmail.com"

SHELL = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} — Universe Simulator</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#05060a">
<link rel="icon" href="../assets/icon.png">
<link rel="stylesheet" href="../assets/site.css">
</head>
<body>
<nav class="top">
  <div class="wrap">
    <a class="brand" href="../"><img src="../assets/icon.png" alt="">Universe Simulator</a>
    <div class="links">
      <a href="../guide/">Guide</a>
      <a href="../support/">Support</a>
      <a href="../privacy/">Privacy</a>
    </div>
  </div>
</nav>
<main class="doc">
{body}
</main>
<footer>
  <div class="wrap">
    <span>© 2026 Tai Pham</span>
    <div class="links">
      <a href="../">Home</a><a href="../guide/">User guide</a><a href="../support/">Support</a>
      <a href="../privacy/">Privacy</a><a href="../terms/">Terms</a><a href="../attribution/">Credits</a>
    </div>
  </div>
</footer>
</body>
</html>
"""

PRIVACY = f"""
<h1>Privacy Policy</h1>
<p class="meta">Effective {EFFECTIVE} · Universe Simulator for iPhone and iPad</p>
<p>Universe Simulator ("the app") is developed by Tai Pham ("we"). The app works without an account. This policy explains what data is involved and why.</p>
<div class="card">
<h2 style="margin-top:0">Summary</h2>
<ul>
<li>No account, no sign-in. The app never asks for your name or email.</li>
<li>Your settings and progress stay on your device.</li>
<li>The free version shows ads from Google AdMob. Personalised ads are shown only with your consent where the law requires it. Any purchase removes all ads.</li>
<li>Anonymous crash reports and basic usage statistics help us fix bugs (Firebase Crashlytics and Analytics, no advertising use).</li>
<li>Purchases are processed by Apple. We never see your payment details.</li>
</ul>
</div>

<h2>1. Data stored on your device</h2>
<p>Preferences (graphics quality, units, app icon, tips you have already seen, the last version you opened) are stored in the app's private storage on your device. They are included in your device backups according to your settings. We cannot access them. Deleting the app deletes them.</p>

<h2>2. Advertising (free version only)</h2>
<p>The free version uses Google AdMob to show banners in lists and, at most every few minutes, a skippable full-screen ad after a finished simulation — never on top of a running simulation. Google may collect your device's advertising identifier (IDFA), IP address, approximate location derived from it, device type and ad interactions to serve, limit, measure and — if you allow it — personalise ads. Ads are restricted to general-audience content.</p>
<p><b>Consent.</b> In the EEA, the UK and Switzerland we use Google's User Messaging Platform to ask for your consent. You can change your choice at any time in Settings → Ad privacy choices.</p>
<p><b>App Tracking Transparency.</b> iOS asks your permission before the advertising identifier can be used. If you decline, only non-personalised ads are shown.</p>
<p>See <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from apps that use its services</a>. After you buy No Ads or Pro, the ad SDK is not started.</p>

<h2>3. Crash reports and statistics</h2>
<p>We use Google Firebase Crashlytics and Firebase Analytics (project hosted by Google) to receive crash reports and anonymous events such as "simulation started" or "paywall shown". These include device model, OS version, app version, a random installation identifier and the stack trace of a crash. They are not linked to your identity, not used for advertising and kept for up to 90 days (crash reports) or 14 months (statistics). See <a href="https://firebase.google.com/support/privacy">Firebase privacy information</a>.</p>

<h2>4. Purchases</h2>
<p>No Ads, Pro Lifetime and the Pro Yearly subscription are handled by Apple through the App Store. Apple tells the app which purchases are active; we do not receive your name, Apple Account or payment information. See <a href="https://www.apple.com/legal/privacy/">Apple's Privacy Policy</a>.</p>

<h2>5. Optional downloads</h2>
<p>Optional high-resolution content may be downloaded from GitHub (github.com). As with any web request, GitHub receives your IP address and standard request headers. No identifier of yours is sent.</p>

<h2>6. Contacting us</h2>
<p>If you email us, we receive your email address and what you write, and use it only to reply. We delete support emails when they are no longer needed.</p>

<h2>7. Children</h2>
<p>The app is suitable for all ages but is not directed at children under 13, and we do not knowingly collect personal information from children. Ads are limited to general-audience content.</p>

<h2>8. Your rights</h2>
<p>Depending on where you live (for example under the GDPR, UK GDPR, CCPA/CPRA or the Australian Privacy Act) you may have the right to access, correct or delete personal data and to object to processing. We hold almost no personal data; most requests are fulfilled by deleting the app or changing your ad choices. For anything else, email us. We do not sell or share personal information for cross-context behavioural advertising beyond what you consent to in the ad prompt.</p>

<h2>9. Changes</h2>
<p>If this policy changes we will update this page and the effective date above.</p>

<h2>Contact</h2>
<p>Tai Pham — <a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""

TERMS = f"""
<h1>Terms of Use</h1>
<p class="meta">Effective {EFFECTIVE}</p>
<p>Universe Simulator is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Standard Licensed Application End User License Agreement</a>, together with these terms.</p>
<h2>Purchases</h2>
<ul>
<li><b>No Ads</b> ($4.99) and <b>Pro Lifetime</b> ($19.99) are one-time purchases. Prices are shown in your local currency in the app and may vary by country.</li>
<li><b>Pro Yearly</b> ($14.99 per year) is an auto-renewable subscription, with a 7-day free trial for eligible new subscribers. Payment is charged to your Apple Account when you confirm the purchase (or when the trial ends). It renews automatically unless cancelled at least 24 hours before the end of the current period. Your account is charged for renewal within 24 hours before the end of the period. Manage or cancel the subscription in your App Store account settings. Any unused part of a free trial is forfeited when you buy a subscription.</li>
<li>Purchases can be restored on any device signed in with the same Apple Account (Settings → Restore purchases) and are shared with Family Sharing.</li>
<li>Refunds are handled by Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</li>
<li>Content that is free in version 1.0 remains free in later versions.</li>
</ul>
<h2>Educational content</h2>
<p>Simulations are simplified models made to run in real time on a phone. Data in the library comes from public scientific sources and can change as measurements improve. The app is for education and entertainment, not for research or safety decisions.</p>
<h2>Contact</h2>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
"""

SUPPORT = f"""
<h1>Support</h1>
<p>We usually answer within 48 hours. Write to <a href="mailto:{EMAIL}?subject=Universe%20Simulator%20support">{EMAIL}</a> and include your device model and iOS version.</p>
<h2>Purchases</h2>
<details><summary>I bought Pro or No Ads but it isn't unlocked</summary><p>Open Settings → Restore purchases while signed in with the Apple Account you used to buy. If you are in a Family Sharing group, make sure purchase sharing is on. If it still doesn't unlock, email us — we will fix it.</p></details>
<details><summary>How do I cancel Pro Yearly?</summary><p>Settings in the app → Manage subscription, or iPhone Settings → your name → Subscriptions. Cancel at least 24 hours before the renewal date.</p></details>
<details><summary>Can I get a refund?</summary><p>Refunds are handled by Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p></details>
<details><summary>I have a promo code</summary><p>Settings → Redeem code, or the App Store app → your account → Redeem Gift Card or Code.</p></details>
<h2>Performance</h2>
<details><summary>The app is slow or my phone gets warm</summary><p>Settings → Graphics quality → Battery saver. Simulations use real physics and run in slow motion on older devices; the clock at the top always shows true simulated time.</p></details>
<details><summary>Simulations look different each time</summary><p>Small differences in timing change the outcome a little, just like the real chaotic physics of impacts.</p></details>
<h2>Using the app</h2>
<p>See the <a href="../guide/">user guide</a>. In the app you can also replay all tips from Settings → Show tips again.</p>
<h2>Ads and privacy</h2>
<details><summary>How do I change my ad consent?</summary><p>Settings → Ad privacy choices (shown where consent applies). See the <a href="../privacy/">privacy policy</a>.</p></details>
"""

GUIDE_ITEMS = [
    ("Explore", "Pinch to zoom. Distances in space are enormous, so zoom is logarithmic: a few pinches take you from a planet to the whole Solar System and beyond. Drag with one finger to orbit. Tap a name to fly there; double-tap empty space to zoom in. Use the time bar to watch planets move along their real orbits, forwards or backwards."),
    ("Search", "Tap the search field to find any planet, star, black hole, galaxy or nebula. Objects marked with a lock are part of Pro."),
    ("Library", "Browse the largest stars, black holes, exoplanets, galaxies and nebulae. Tap any card to open the 3D viewer: spin it, zoom in, show the cutaway, share a picture. Tap empty space to hide the facts panel."),
    ("Compare", "Add objects with +. They stand side by side at true scale. Tap a name to fly to it, tap again to see the whole row. Try the presets at the bottom."),
    ("Simulate", "Pick a scenario, tap the sliders button to change mass, speed or angle, then play. Drag the timeline to rewind, choose 0.25× for slow motion, and share a snapshot. Tap the scene to hide the controls."),
    ("Settings", "Change the app icon (all plans), graphics quality, units, orbit lines and labels. Restore purchases, redeem codes and replay tips."),
]

GUIDE = "<h1>User guide</h1><p>Every screen also shows animated tips the first time you open it.</p>" + "".join(
    f'<div class="card" style="margin:16px 0"><h2 style="margin-top:0">{t}</h2><p>{d}</p></div>' for t, d in GUIDE_ITEMS
)

ATTRIBUTION = """
<h1>Credits</h1>
<h2>Images</h2>
<ul>
<li>Planet and Sun surface textures: <a href="https://www.solarsystemscope.com/textures/">Solar System Scope</a>, licensed <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, based on NASA imagery. Resized.</li>
<li>All other visuals (stars, black holes, galaxies, nebulae, simulations) are rendered procedurally by the app.</li>
</ul>
<h2>Data</h2>
<ul>
<li>Planetary orbital elements: E. M. Standish, "Keplerian Elements for Approximate Positions of the Major Planets", NASA JPL.</li>
<li>Planetary and moon physical data: NASA Planetary Fact Sheets.</li>
<li>Stellar radii, temperatures and distances: published values compiled from the literature and SIMBAD; radii of the largest stars are uncertain and marked as estimates.</li>
<li>Black hole masses: Event Horizon Telescope (M87*, Sgr A*), Gaia DR3 (Gaia BH1, BH3) and published estimates.</li>
<li>Exoplanets: NASA Exoplanet Archive.</li>
</ul>
<h2>Software</h2>
<ul>
<li>Rendering: <a href="https://wgpu.rs">wgpu</a> (MIT / Apache-2.0), glam, naga.</li>
<li>Bindings: Mozilla UniFFI (MPL-2.0). Parallelism: rayon.</li>
<li>Google Mobile Ads SDK, User Messaging Platform, Firebase Crashlytics and Analytics.</li>
</ul>
"""

PAGES = {
    "privacy": ("Privacy Policy", "How Universe Simulator handles data.", PRIVACY),
    "terms": ("Terms of Use", "Terms of use and purchases.", TERMS),
    "support": ("Support", "Help with Universe Simulator.", SUPPORT),
    "guide": ("User guide", "How to use Universe Simulator.", GUIDE),
    "attribution": ("Credits", "Image and data credits.", ATTRIBUTION),
}

for slug, (title, desc, body) in PAGES.items():
    d = ROOT / slug
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(SHELL.format(title=title, desc=desc, body=body), encoding="utf-8")
    print("wrote", d / "index.html")
