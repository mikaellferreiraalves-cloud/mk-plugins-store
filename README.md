# MK Plugins — loja de plugins do Dolphy

Catálogo próprio de plugins do Dolphy (substitui a fonte oficial, que parou
de funcionar). O app lê o `index.json` deste repositório e baixa os arquivos
`.dolphyplugin` da pasta `plugins/`, conferindo o SHA-256 antes de instalar.

> ⚠️ Plugin é código executável e pode acessar recursos do app e do aparelho.
> Instale só de fontes confiáveis e leia o código antes de usar.

## Como publicar no GitHub

1. Crie um repositório **público** no GitHub (ex.: `mk-plugins-store`).
2. Envie **todo o conteúdo desta pasta** para a raiz do repositório
   (`index.json`, `plugins/`, `gerar_index.py`, `README.md`).
3. No código do Dolphy, abra
   `app/src/main/java/com/droid/dolphy/plugin/store/PluginStore.kt`,
   objeto `MkPluginsStore`, e troque:
   - `GITHUB_USER = "[MEU_USUARIO_GITHUB]"` → seu usuário do GitHub;
   - `GITHUB_REPO = "[MEU_REPOSITORIO_PLUGINS]"` → nome do repositório.
4. Recompile o app. A fonte padrão passa a ser:
   `https://raw.githubusercontent.com/<usuario>/<repositorio>/HEAD/index.json`

Sem recompilar, qualquer usuário também pode adicionar a loja manualmente:
no Dolphy, Loja de Plugins → ícone de fontes → colar
`github.com/<usuario>/<repositorio>` (ou o link direto do `index.json`).

## Como adicionar ou atualizar um plugin

1. Coloque o arquivo `plugins/<nome>.dolphyplugin`.
2. (Opcional) Crie `plugins/<nome>.meta.json` com nome, versão, autor e
   descrições — veja os exemplos já na pasta. Sem o `.meta.json`, o script
   lê `__name__`, `__version__`, `__author__` e `__description__` do
   próprio plugin.
3. Rode `python3 gerar_index.py` — ele recalcula `sha256` e `size_bytes`
   e atualiza o `index.json`.
4. Faça commit e push. Quem tiver a fonte no app vê a novidade ao atualizar
   o catálogo; atualização de plugin instalado só é automática se o usuário
   ativar isso nas configurações da loja.

Para atualizar um plugin existente: substitua o arquivo, suba a versão no
`.meta.json` (ou no `__version__` do plugin), rode o script e faça push.

## Formato do index.json

```json
{
  "plugins": [
    {
      "id": 1,
      "name": "Wi-Fi Scanner MD3E",
      "version": "1.0.0",
      "author": "Dolphy",
      "description": {
        "pt": "Escaneador Wi-Fi com detalhes de conexão e canal",
        "en": "Wi-Fi scanner with connection and channel details",
        "ru": "Wi-Fi-сканер с деталями подключения и канала"
      },
      "file": "plugins/wifi_scanner_md3e.dolphyplugin",
      "download_url": "",
      "post_url": "",
      "sha256": "<hash sha256 do arquivo .dolphyplugin>",
      "size_bytes": 7800,
      "updated_at": "2026-12-19"
    }
  ]
}
```

| Campo | Obrigatório | Descrição |
|---|---|---|
| `id` | sim | Número único do plugin no catálogo |
| `name` | sim | Nome exibido na loja |
| `version` | sim | Versão (comparada com a instalada para detectar atualização) |
| `author` | não | Autor exibido antes de instalar |
| `description.pt/en/ru` | não | Descrição por idioma; o app usa a do idioma atual e cai para inglês se faltar. Catálogos antigos sem `pt` continuam funcionando |
| `file` | sim* | Caminho do arquivo no repositório |
| `download_url` | não | URL HTTPS direta do arquivo; vazio = baixa de `file` no mesmo repositório |
| `post_url` | não | Link HTTPS de discussão/post sobre o plugin |
| `sha256` | recomendado | Hash do arquivo; o app recusa instalar se não conferir |
| `size_bytes` | recomendado | Tamanho exibido antes de instalar |
| `updated_at` | não | Data `AAAA-MM-DD` (ordenação do catálogo) |

\* Informe `file` ou `download_url`. Só links **HTTPS** são aceitos para
catálogo e download.
