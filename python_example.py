"""Documentation-only local REST example. No Apify run is started."""

import json
from urllib.request import Request, urlopen

payload = {
    "schema_version": "aura.gateway.v1",
    "documents": [{
        "document_id": "synthetic-catalog-001",
        "input_format": "json",
        "content": json.dumps({
            "products": [
                {"id": "p-1", "name": "İstanbul çayı", "stock": True},
                {"id": "p-2", "name": "Café au lait", "stock": False},
            ]
        }, ensure_ascii=False, separators=(",", ":")),
    }],
    "tokenizer_name": "cl100k_base",
    "use_aura_pack": True,
}

request = Request(
    "http://127.0.0.1:8765/v1/compress",
    data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urlopen(request, timeout=30) as response:
    print(json.dumps(json.load(response), ensure_ascii=False, indent=2))
