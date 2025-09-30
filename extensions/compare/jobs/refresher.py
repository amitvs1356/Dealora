import os, sqlite3, datetime as dt
from .providers import PROVIDERS

DB = os.environ.get("DEALORA_COMPARE_DB","/srv/dealora/data/compare.db")

def ensure_product(con, title):
    cur = con.cursor()
    cur.execute("SELECT id FROM products WHERE title=?", (title,))
    row = cur.fetchone()
    if row: return row[0]
    cur.execute("INSERT INTO products(title) VALUES(?)", (title,))
    con.commit()
    return cur.lastrowid

def store_offer(con, pid, o):
    cur = con.cursor()
    cur.execute("""INSERT INTO offers(product_id, site, price, currency, in_stock, offer_text, product_url, affiliate_url, fetched_at)
                   VALUES (?,?,?,?,?,?,?,?,CURRENT_TIMESTAMP)""",
                (pid, o.get("site"), o.get("price"), o.get("currency","INR"), int(o.get("in_stock",1)),
                 o.get("offer_text"), o.get("product_url"), o.get("affiliate_url")))
    con.commit()

def refresh_query(query:str):
    con = sqlite3.connect(DB)
    pid = ensure_product(con, query)  # for demo, treat query as product title
    # wipe old offers for this demo title
    con.execute("DELETE FROM offers WHERE product_id=?", (pid,))
    for provider in PROVIDERS:
        for o in provider(query):
            store_offer(con, pid, o)
    con.close()
    return pid
