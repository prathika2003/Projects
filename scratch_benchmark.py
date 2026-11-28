import sqlite3
import time

conn = sqlite3.connect('instance/civicsense.db')
c = conn.cursor()

queries = [
    ("Category Aggregation", "SELECT category, COUNT(*) FROM complaints GROUP BY category"),
    ("Status Aggregation", "SELECT status, COUNT(*) FROM complaints GROUP BY status"),
    ("Borough Aggregation", "SELECT borough, COUNT(*) FROM complaints GROUP BY borough"),
    ("Date Range Filter", "SELECT * FROM complaints WHERE created_at >= '2026-01-01' ORDER BY created_at DESC"),
    ("Status & Borough Compound", "SELECT * FROM complaints WHERE status = 'Submitted' AND borough = 'KORAMANGALA'"),
    ("Embeddings Lookup", "SELECT * FROM complaint_embeddings WHERE complaint_id = 1")
]

results = []
for label, q in queries:
    # Warmup
    c.execute(q).fetchall()
    t0 = time.perf_counter()
    iterations = 1000
    for _ in range(iterations):
        c.execute(q).fetchall()
    avg_ms = ((time.perf_counter() - t0) * 1000) / iterations
    results.append((label, avg_ms))
    print(f"{label:30s}: {avg_ms:.4f} ms per query")

conn.close()
