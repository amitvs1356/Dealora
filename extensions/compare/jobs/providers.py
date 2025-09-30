import time, random
from typing import List, Dict

# Placeholder providers; replace with real APIs/affiliates
def fetch_amazon(query:str)->List[Dict]:
    # demo records
    return [
        {"site":"Amazon","title":f"{query} (Amazon)","price":random.uniform(499,1999),"currency":"INR","in_stock":1,
         "product_url":"https://www.amazon.in/s?k="+query,"affiliate_url":None,"offer_text":"Lightning deal"},
    ]
def fetch_flipkart(query:str)->List[Dict]:
    return [
        {"site":"Flipkart","title":f"{query} (Flipkart)","price":random.uniform(499,1999),"currency":"INR","in_stock":1,
         "product_url":"https://www.flipkart.com/search?q="+query,"affiliate_url":None,"offer_text":"Bank offer"},
    ]

PROVIDERS=[fetch_amazon, fetch_flipkart]
