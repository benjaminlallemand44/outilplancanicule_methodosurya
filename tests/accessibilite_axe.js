// Campagne d'accessibilité (docs/rapport_accessibilite.md) : axe-core + clavier sur 13 écrans des trois parcours.
// Usage : npm install axe-core@4.10.2 (dans un dossier de travail), puis, l'application lancée sur le port 8605 :
//   AXE=<chemin de axe.min.js> node tests/accessibilite_axe.js resultats.json
const { chromium } = require('playwright');
const fs = require('fs');
const AXE = fs.readFileSync(process.env.AXE, 'utf8');
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  const w = (ms = 3500) => p.waitForTimeout(ms);
  const res = {};
  const audit = async (nom) => {
    await p.addScriptTag({ content: AXE });
    const r = await p.evaluate(async () => {
      const out = await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'best-practice'] });
      return out.violations.map(v => ({ id: v.id, impact: v.impact, aide: v.help, n: v.nodes.length,
        exemples: v.nodes.slice(0, 3).map(n => n.target.join(' ') + ' :: ' + (n.html || '').slice(0, 140)) }));
    });
    // clavier : 25 tabulations, élément focalisé et focus visible
    await p.mouse.click(5, 5);
    const tabs = [];
    for (let i = 0; i < 25; i++) {
      await p.keyboard.press('Tab');
      tabs.push(await p.evaluate(() => { const e = document.activeElement; if (!e) return null;
        const st = getComputedStyle(e); const nom = (e.getAttribute('aria-label') || e.innerText || e.value || e.title || '').trim().slice(0, 50);
        return { tag: e.tagName, role: e.getAttribute('role'), nom, outline: st.outlineStyle + ' ' + st.outlineWidth, ombre: st.boxShadow !== 'none' }; }));
    }
    res[nom] = { violations: r, clavier: tabs };
    console.log(nom, r.map(v => `${v.id}(${v.impact},${v.n})`).join(' '));
  };
  const nav = async (re) => { await p.locator('.st-key-etapes button').filter({ hasText: re }).first().click(); await w(2600); };
  await p.goto('http://localhost:8605'); await w(4500);
  await audit('depart');
  await p.getByText('Reprendre une saisie existante').click(); await w(800);
  await p.getByRole('button', { name: "Charger l'école type du Sud" }).click(); await w();
  await p.getByRole('button', { name: 'Commencer — diagnostic complet' }).click(); await w(2600);
  await audit('identification');
  await nav(/Bâtiment/); await audit('batiment');
  await nav(/Locaux/); await audit('locaux_liste');
  await p.getByRole('button', { name: /Modifier/ }).first().click(); await w(2600); await audit('local_fiche');
  await p.getByRole('button', { name: /Liste des locaux/ }).click(); await w(2000);
  await nav(/Façades/); await audit('facades');
  await nav(/Questionnaires/); await audit('questionnaires');
  await nav(/Vérification/); await audit('verification');
  await nav(/Documents/); await audit('documents');
  await p.locator('.st-key-vers_travaux button').first().click(); await w(3000); await audit('preprogramme');
  await nav(/Accompagnement/); await audit('accompagnement');
  await nav(/Consultations/); await audit('consultations');
  const u = p; await u.goto('http://localhost:8605/?questionnaire=demo'); await w(4000); await audit('questionnaire_repondant');
  fs.writeFileSync(process.argv[2], JSON.stringify(res, null, 1));
  await b.close();
})();
