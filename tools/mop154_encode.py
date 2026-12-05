"""Mop-up-154 encoder: note-only update to the tetouan-ma 1956-07-01
estimated row recording the blocked BVPH + BNE legs. No offsets, instants,
certainty, or city counts change. Read-modify-write on disk only."""
import json

PATH = "data/cities.json"

with open(PATH, encoding="utf-8") as f:
    data = json.load(f)
before = len(data)

city = data["tetouan-ma"]
row = [o for o in city["overrides"] if o["at_utc"].startswith("1956-07-01")][0]
assert row["offset_before_s"] == 3600 and row["offset_after_s"] == 0
assert row["certainty"] == "estimated"
assert "Mop-up-154" not in row["note"]
row["note"] += (
    " Mop-up-154 (2 Nov 2026): BVPH renamed-title leg BLOCKED again, new failure "
    "mode -- publication route idPublicacion=1000483 returned 'Error obteniendo las "
    "publicaciones', advanced search 'Error creando el indice jerarquico', OCR results "
    "'Error obteniendo los resultados del indice', header search HTTP 500; BNE "
    "Hemeroteca Digital leg BLOCKED by Cloudflare human-verification (verify-then-reset "
    "pattern, 10 attempts across 3 tabs; one briefly-working tab ran a mis-targeted "
    "full-text search instead of a title search, proving nothing about Diario de Africa "
    "holdings). No July 1956 gazette issue and no Diario de Africa issue was read; "
    "neither leg is a negative. This estimated row stands."
)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
    f.write("\n")

with open(PATH, encoding="utf-8") as f:
    after = len(json.load(f))
assert before == after, (before, after)
print(f"cities keys before={before} after={after}; tetouan-ma 1956 row note updated, no data change")
