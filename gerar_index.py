#!/usr/bin/env python3
"""Gera/atualiza o index.json da loja MK Plugins a partir da pasta plugins/.

Uso:
    python3 gerar_index.py

Para cada arquivo plugins/*.dolphyplugin:
  - calcula sha256 e size_bytes automaticamente;
  - lê nome/versão/autor/descrição de plugins/<nome>.meta.json, se existir;
  - senão, tenta ler __name__/__version__/__author__/__description__ do
    próprio arquivo do plugin.
Para adicionar um plugin novo: coloque o .dolphyplugin em plugins/
(opcionalmente um .meta.json ao lado) e rode este script de novo.
"""
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(__file__).resolve().parent
PLUGINS_DIR = BASE / "plugins"
INDEX = BASE / "index.json"


def campo_do_plugin(texto: str, campo: str) -> str:
    m = re.search(rf'(?m)^__{campo}__\s*=\s*["\'](.*?)["\']\s*$', texto)
    return m.group(1).strip() if m else ""


def main() -> None:
    PLUGINS_DIR.mkdir(exist_ok=True)
    plugins = []
    arquivos = sorted(PLUGINS_DIR.glob("*.dolphyplugin"))
    for i, arquivo in enumerate(arquivos, start=1):
        dados = arquivo.read_bytes()
        texto = dados.decode("utf-8", errors="replace")
        meta = {}
        meta_path = arquivo.with_suffix(".meta.json")
        if meta_path.exists():
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        descricao = meta.get("description") or {}
        if isinstance(descricao, str):
            descricao = {"pt": descricao, "en": descricao, "ru": ""}
        en = descricao.get("en") or campo_do_plugin(texto, "description")
        plugins.append({
            "id": meta.get("id", i),
            "name": meta.get("name") or campo_do_plugin(texto, "name") or arquivo.stem,
            "version": meta.get("version") or campo_do_plugin(texto, "version") or "1.0",
            "author": meta.get("author") or campo_do_plugin(texto, "author"),
            "description": {
                "pt": descricao.get("pt") or en,
                "en": en,
                "ru": descricao.get("ru", ""),
            },
            "file": f"plugins/{arquivo.name}",
            # Vazio = o app baixa de <mesma pasta do index.json>/plugins/<arquivo>.
            # Preencha só se quiser hospedar o arquivo em outro lugar (HTTPS).
            "download_url": meta.get("download_url", ""),
            "post_url": meta.get("post_url", ""),
            "sha256": hashlib.sha256(dados).hexdigest(),
            "size_bytes": len(dados),
            "updated_at": meta.get("updated_at") or datetime.fromtimestamp(
                arquivo.stat().st_mtime, tz=timezone.utc
            ).strftime("%Y-%m-%d"),
        })
    INDEX.write_text(
        json.dumps({"plugins": plugins}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"index.json gerado com {len(plugins)} plugin(s): {INDEX}")


if __name__ == "__main__":
    main()
