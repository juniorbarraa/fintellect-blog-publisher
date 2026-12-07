# Fintellect Lab — Publicação automática no blog (Blogger)

Publica artigos no blog **Fintellect Lab (https://fintellectlab.blogspot.com)**
usando **somente a API oficial do Blogger (v3)**. Nada de bot, cookie,
Selenium ou ferramenta não oficial — esse é o caminho sancionado pelo
Google e o único que não coloca o blog em risco.

Modelo copiado do uploader do YouTube (`fintellect-yt-uploader`): mesma
estrutura de fila (`queue.json`), mesmos modos (`test`/`next`/`all`),
mesmo workflow (cron + disparo manual, commita a fila de volta).

## Como funciona

1. O artigo fica em Markdown na pasta `artigos/` deste repo.
2. Uma entrada em `queue.json` diz: arquivo, título, labels, descrição de
   busca e a hora de publicar (`publish_at`, opcional).
3. O GitHub Actions converte Markdown → HTML, publica como **LIVE** ou
   **SCHEDULED** (o Blogger publica sozinho na hora marcada) e atualiza a
   fila com o link do post.
4. Depois de publicar, a fila é atualizada e commitada de volta no repo.

## REGRA PERMANENTE — leia antes de usar

**Todo artigo só entra na fila DEPOIS de passar por Humanizer
(`~/workspace/repos/humanizer`) + No AI Slop (`~/workspace/repos/no-ai-slop`)
+ checagem de originalidade.** Os 20 artigos, sem exceção.

O script **impõe** isso: cada item precisa ter
`"checks": {"humanizer": true, "no_ai_slop": true, "originality": true}`.
Sem os três `true`, a publicação é recusada. Este publisher move texto
para o Blogger; ele **não** certifica qualidade.

## Arquivos

| Arquivo | Para quê |
|---|---|
| `publish_post.py` | Publicação pela API oficial do Blogger |
| `publish_next.py` | Lê a fila, converte Markdown e publica (modos `test`, `next`, `all`) |
| `mint_token.py` | Gera o refresh token UMA vez (passo manual com navegador) |
| `queue.json` | A fila (começa com 1 item de exemplo DESATIVADO) |
| `artigos/` | Os artigos em Markdown + `exemplo-artigo.md` (modelo) |
| `.github/workflows/publish.yml` | Workflow: cron a cada 30 min + disparo manual |
| `requirements.txt` | Dependências Python (só bibliotecas oficiais do Google + `markdown`) |
| `SETUP-PT-BR.md` | **Passo a passo completo de instalação — comece por ele** |

## Uso no dia a dia (pelo iPhone)

1. Escreva o artigo em Markdown (ou peça para a Joia escrever).
2. Passe por Humanizer + No AI Slop + originalidade — **obrigatório**.
3. Suba o `.md` em `artigos/` e adicione uma entrada em `queue.json`
   (copie o exemplo: `id`, `file`, `title`, `labels`,
   `search_description`, `status: "pending"` ou `"scheduled"` com
   `publish_at`, e os três checks como `true`).
4. Aguarde o próximo ciclo do cron ou toque em **Run workflow** no app
   (Actions → Publish to Blogger → Run workflow).
5. Confira no Blogger. O post aparece publicado ou agendado.

## Secrets do repositório (Settings → Secrets and variables → Actions)

| Secret | Valor |
|---|---|
| `BLOG_CLIENT_ID` | Client ID do OAuth (o MESMO do uploader do YouTube) |
| `BLOG_CLIENT_SECRET` | Client secret do OAuth (o MESMO do uploader do YouTube) |
| `BLOG_REFRESH_TOKEN` | Refresh token com o escopo do Blogger (passo 5 do SETUP) |

## Limites e observações

- Máximo 3 artigos por execução (bem abaixo de qualquer limite do Blogger).
- A **descrição de busca** (máx. 150 caracteres, o "Search description" do
  Blogger) **não vai pela API** — o script imprime um lembrete com o texto
  para ajustar no Blogger depois de publicar.
- Todo post é publicado como LIVE ou SCHEDULED. Nunca como rascunho
  permanente — o modo `test` é o único que cria rascunho, e o apaga em
  seguida.
- O script recusa publicar se o token não for do blog Fintellect Lab
  (Blogger ID `3400170136970027436`).
