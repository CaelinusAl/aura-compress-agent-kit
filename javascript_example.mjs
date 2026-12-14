// Documentation-only local REST example. No Apify run is started.

const payload = {
  schema_version: "aura.gateway.v1",
  documents: [{
    document_id: "synthetic-catalog-001",
    input_format: "json",
    content: JSON.stringify({
      products: [
        { id: "p-1", name: "İstanbul çayı", stock: true },
        { id: "p-2", name: "Café au lait", stock: false }
      ]
    })
  }],
  tokenizer_name: "cl100k_base",
  use_aura_pack: true
};

const response = await fetch("http://127.0.0.1:8765/v1/compress", {
  method: "POST",
  headers: { "content-type": "application/json" },
  body: JSON.stringify(payload)
});

if (!response.ok) throw new Error("AURA gateway returned " + response.status);
console.log(JSON.stringify(await response.json(), null, 2));
