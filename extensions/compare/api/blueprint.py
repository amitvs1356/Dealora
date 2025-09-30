from flask import Blueprint, request, jsonify, render_template_string
import os, sqlite3, time
import redis

bp = Blueprint("compare", __name__)
DB = os.environ.get("DEALORA_COMPARE_DB", "/srv/dealora/data/compare.db")
r = redis.Redis(host=os.environ.get("REDIS_HOST","127.0.0.1"), port=int(os.environ.get("REDIS_PORT","6379")), decode_responses=True)

def q(db, sql, params=()):
    con = sqlite3.connect(db); con.row_factory = sqlite3.Row
    cur = con.execute(sql, params); rows = cur.fetchall(); con.close(); return [dict(r) for r in rows]

@bp.get("/api/search")
def api_search():
    qstr = (request.args.get("q") or "").strip()
    if not qstr:
        return jsonify([])
    # naive demo: title LIKE; later replace with embeddings/fuzzy
    products = q(DB, "SELECT id, title, brand, image FROM products WHERE title LIKE ? ORDER BY id DESC LIMIT 25", (f"%{qstr}%",))
    # attach best price
    for p in products:
        offer = q(DB, "SELECT site, price, currency, in_stock, affiliate_url, fetched_at FROM offers WHERE product_id=? ORDER BY price ASC LIMIT 1", (p["id"],))
        p["best_offer"] = offer[0] if offer else None
    return jsonify(products)

@bp.get("/api/offers")
def api_offers():
    pid = request.args.get("product_id", type=int)
    if not pid:
        return jsonify([])
    offers = q(DB, "SELECT site, price, currency, in_stock, offer_text, affiliate_url, product_url, fetched_at FROM offers WHERE product_id=? ORDER BY price ASC", (pid,))
    return jsonify(offers)

# very small Admin UI (still on same port 5009, path /admin/compare)
TABLE_HTML = """
<!doctype html><title>Compare Admin</title>
<style>body{font:14px/1.4 system-ui,Segoe UI,Roboto,Arial} table{border-collapse:collapse;width:100%} td,th{border:1px solid #ddd;padding:8px}</style>
<h2>Compare Admin</h2>
<form method=get action="/admin/compare">
  <input name=q placeholder="Search product..." value="{{q or ''}}" style="width:320px">
  <button>Search</button>
  <a href="/admin/compare/refresh?q={{q or ''}}">Refresh Now</a>
</form>
{% if items %}
<table>
  <thead><tr><th>Product</th><th>Best Price</th><th>Offers</th></tr></thead>
  <tbody>
  {% for p in items %}
    <tr>
      <td>#{{p.id}} {{p.title}} {% if p.brand %}<small>({{p.brand}})</small>{% endif %}</td>
      <td>
        {% if p.best_offer %}
           ₹{{"%.2f"|format(p.best_offer.price)}} {{p.best_offer.currency}} @ {{p.best_offer.site}}
           <small>({{p.best_offer.fetched_at}})</small>
        {% else %}-{% endif %}
      </td>
      <td><a href="/admin/compare/offers?product_id={{p.id}}">view</a></td>
    </tr>
  {% endfor %}
  </tbody>
</table>
{% elif q %}<p>No results</p>{% endif %}
"""

@bp.get("/admin/compare")
def admin_compare():
    qstr = (request.args.get("q") or "").strip()
    items=[]
    if qstr:
        # call own /api/search locally (avoid redis cache here)
        items = q(DB, "SELECT id, title, brand FROM products WHERE title LIKE ? ORDER BY id DESC LIMIT 25", (f"%{qstr}%",))
        for p in items:
            offer = q(DB, "SELECT site, price, currency, in_stock, affiliate_url, fetched_at FROM offers WHERE product_id=? ORDER BY price ASC LIMIT 1", (p["id"],))
            p["best_offer"] = offer[0] if offer else None
    return render_template_string(TABLE_HTML, q=qstr, items=items)

@bp.get("/admin/compare/offers")
def admin_compare_offers():
    pid = request.args.get("product_id", type=int)
    if not pid: return "Missing product_id", 400
    offers = q(DB, "SELECT site, price, currency, in_stock, offer_text, affiliate_url, product_url, fetched_at FROM offers WHERE product_id=? ORDER BY price ASC", (pid,))
    rows = "".join([f"<tr><td>{o['site']}</td><td>₹{o['price']:.2f} {o['currency']}</td><td>{'yes' if o['in_stock'] else 'no'}</td><td>{o['offer_text'] or ''}</td><td><a href='{o['affiliate_url'] or o['product_url']}' target=_blank>open</a></td><td>{o['fetched_at']}</td></tr>" for o in offers])
    html = f"""<!doctype html><title>Offers</title><style>td,th{{border:1px solid #ddd;padding:8px}}table{{border-collapse:collapse}}</style>
    <h3>Offers for product #{pid}</h3><table><thead><tr><th>Site</th><th>Price</th><th>In stock</th><th>Offer</th><th>Link</th><th>Fetched</th></tr></thead><tbody>{rows}</tbody></table>"""
    return html
