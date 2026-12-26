"""Rapport autonome, lisible sans serveur et sans JavaScript."""

from html import escape

NAMES = {"B0": "Toutes les baisses", "B1": "Liquidités", "H01": "Financement élevé",
         "H02": "Liquidité", "H03": "Encours en baisse", "H04": "Financement et liquidité"}


def num(value):
    return "—" if value is None else f"{value:,.2f}".replace(",", " ").replace(".", ",")


def render(result, meta):
    stats = result["summary"]
    scale = max([abs(x["net"] or 0) for x in stats] + [0.01])
    bars, table = [], []
    for x in stats:
        r = x["rule"]
        val = x["net"]
        w = 50 * abs(val or 0) / scale
        left = 50 - w if (val or 0) < 0 else 50
        color = "#c25337" if (val or 0) < 0 else "#008376"
        bars.append(f'<div class="bar"><span><b>{r}</b> {NAMES[r]}</span>'
                    f'<div class="axis"><i style="left:{left}%;width:{w}%;background:{color}"></i></div>'
                    f'<strong>{num(val)}</strong></div>')
        cells = [r, x["trades"], x["missing"], x["refused"], num(x["fees"]), num(val),
                 num(x["delta_B0"]), num(x["random_median"]), num(x["without_best"]),
                 num(x["drawdown_pct"]), x["status"]]
        table.append("<tr>" + "".join(f"<td>{a}</td>" for a in cells) + "</tr>")
    cfg = meta["settings"]
    kind = escape(meta["source"])
    return f"""<!doctype html>
<html lang="fr"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Capricorne · {kind}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0 auto;background:#f4f6f2;color:#12333c;font:16px/1.5 system-ui;max-width:1120px;padding:3vw}}
header,section{{padding:clamp(16px,3vw,34px);background:white;border-radius:16px;margin:12px 0}}
header{{background:#102d39;color:white}}small,b{{color:#007667}}header small{{color:#93f2cf;letter-spacing:.08em}}
h1,h2,p{{margin:0 0 .55em}}h1{{font-size:clamp(24px,5vw,42px);line-height:1.15}}h2{{font-size:20px}}
p,footer{{font-size:14px}}.bar{{display:grid;grid-template-columns: minmax(200px,28%) 1fr 85px;gap:12px;align-items:center;margin:.9em 0; font-size:14px}}
.axis{{position:relative;background:linear-gradient(to right,#f1f5f4 49.8%,#91aba8 49.8% 50.2%,#f1f5f4 50.2%);height:22px}}
i{{position:absolute;height:14px;top:4px}}strong,td,th{{text-align:right;font-variant-numeric:tabular-nums}}
.wrap{{overflow:auto}}table{{border-collapse:collapse;white-space:nowrap;width:100%;font-size:13px}}td,th{{padding:10px 8px;border-bottom:1px solid #dae5e3}}td:first-child,th:first-child{{position:sticky;left:0;background:white;font-weight:bold;text-align:left}}
@media(max-width:600px){{.bar{{grid-template-columns:1fr 68px;gap:3px}}.bar span{{grid-column:1/-1}}}}
</style>
<header><small>CAPRICORNE &nbsp; / &nbsp; {kind.upper()}</small>
<h1>Rebond du bitcoin à quatre heures</h1>
<p>{meta['start'][:10]} au {meta['end'][:10]} UTC · {meta['rows']} heures · {result['events']} événements complets · {result['incomplete']} en fin de fenêtre sans sortie.</p>
<p>Simulation uniquement. Aucun résultat n’est validé pour le trading réel.</p></header>
<section><h2>Résultat net en unités de cotation</h2>
<p>Capital initial de {num(cfg['capital'])} · {num(cfg['size'])} par entrée · frais de {num(cfg['fee_bps'])} pb et glissement de {num(cfg['slippage_bps'])} pb par côté · délai de {cfg['lag']} h.</p>
{''.join(bars)}
<p>La ligne centrale marque zéro. Le tiret indique un résultat indisponible.</p></section>
<section><h2>Comparaisons et contrôles</h2><div class="wrap"><table>
<thead><tr><th>Règle</th><th>Trades</th><th>Manquants</th><th>Refus</th><th>Frais</th><th>Net</th>
<th>Écart B0</th><th>Hasard</th><th>Sans 1er gain</th><th>Recul %</th><th>État</th></tr></thead>
<tbody>{''.join(table)}</tbody></table></div>
<p>Hasard = médiane de 501 sous-échantillons de B0 à nombre de trades égal. Recul = baisse maximale du capital depuis son sommet sur les observations horaires.</p>
<p>Une variante bloquée garde les décisions observables dans le journal. Son résultat agrégé est masqué. Les coûts fixes, les impôts et l’impact au-delà de la quantité disponible ne sont pas modélisés.</p></section>
<footer>Campagne {meta['id']} · version {meta['version']} · Rapport descriptif, sans test de significativité ni sélection automatique.</footer></html>"""
