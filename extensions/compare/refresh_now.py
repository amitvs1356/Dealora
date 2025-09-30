import sys; sys.path[:0]=['/root/dealora_protool', '/srv/dealora/toolkit']
from extensions.compare.jobs.refresher import refresh_query
import sys
q = " ".join(sys.argv[1:]).strip() or "iPhone 15"
pid = refresh_query(q)
print("refreshed:", q, "-> product_id", pid)
