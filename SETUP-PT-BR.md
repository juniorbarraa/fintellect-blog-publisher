# Setup — publicação automática do blog Fintellect Lab (passo a passo)

**O que já está pronto:** todos os arquivos do pipeline
(`publish_post.py`, `publish_next.py`, `mint_token.py`, `queue.json` com 1
item de exemplo DESATIVADO, workflow do GitHub Actions, README). Falta só:
ativar a API do Blogger + escopo, gerar o token, criar os secrets e rodar
o teste.

**Blog:** Fintellect Lab — https://fintellectlab.blogspot.com
(Blogger ID `3400170136970027436`).
**Conta dona do blog:** `bodyjun@gmail.com` (owner). `fintellectlab@gmail.com`
é Admin e também funciona se tiver acesso ao Blogger.

**Plano dos artigos:** os 18 restantes (#3–#20) estão em
`~/workspace/goals/blog-de-finan-as-com-seo-fintellect-lab/files/auditoria-seo-plano-18-artigos.md`.
Cadência: 4 por semana (seg/qua/sex/dom) até os 20, depois AdSense.

---

## Passo 1 — Ativar a API do Blogger no projeto existente

Reusa o projeto do uploader do YouTube: **`ringed-tuner-517018-h5`**
(sem cobrança). Não crie outro projeto.

1. Abra https://console.cloud.google.com com a conta `bodyjun@gmail.com`
   (ou `fintellectlab@gmail.com`).
2. No topo, selecione o projeto **`ringed-tuner-517018-h5`**.
3. Menu → **APIs e serviços → Biblioteca** → procure **Blogger API v3** →
   **Ativar**.

## Passo 2 — Adicionar o escopo do Blogger na tela de consentimento
(FAZER ANTES DO PASSO 5)

1. **APIs e serviços → Tela de consentimento OAuth** (ou "Google Auth Platform").
2. A tela já está **PUBLICADA (Produção)** — não mexa nisso.
3. **Escopos → Adicionar:** cole esta linha (além dos escopos do YouTube
   que já estão lá):
   - `https://www.googleapis.com/auth/blogger`
4. Salve. Não precisa republicar o app por adicionar um escopo, mas o
   token do passo 5 tem que ser gerado DEPOIS desta adição.

> ⚠️ O token do YouTube NÃO serve aqui: ele foi gerado só com os escopos
> do YouTube/Drive. O token do blog precisa do escopo do Blogger.

## Passo 3 — Reusar o cliente OAuth (não criar outro)

O cliente OAuth "App para computador" do uploader do YouTube serve para o
blog também. O arquivo `client_secrets.json` é o MESMO da pasta
`fintellect-yt-uploader-clean/` (Client ID `184415420058-aalrvl45...`).

Copie esse arquivo para esta pasta antes do passo 5 e **nunca** o commite.

## Passo 4 — Secrets do repositório (Client ID e Secret já dá para por)

Repo → **Settings → Secrets and variables → Actions → New repository secret**:

| Secret | Valor |
|---|---|
| `BLOG_CLIENT_ID` | O MESMO valor do secret `YT_CLIENT_ID` do repo do YouTube |
| `BLOG_CLIENT_SECRET` | O MESMO valor do secret `YT_CLIENT_SECRET` do repo do YouTube |
| `BLOG_REFRESH_TOKEN` | Refresh token do passo 5 (ainda falta) |

> Os dois primeiros secrets já podem ser copiados agora — são os mesmos
> valores do uploader do YouTube.

## Passo 5 — Gerar o refresh token (passo com navegador)

Na pasta do projeto, com `client_secrets.json` ao lado:

```bash
pip install -r requirements.txt
python3 mint_token.py --client-secrets client_secrets.json
```

1. O script imprime um link. Abra no navegador **logado como
   `bodyjun@gmail.com`** (dona do blog).
2. Escolha a conta do blog e clique em **Permitir** (vai aparecer o escopo
   do Blogger na lista).
3. O navegador vai tentar abrir `http://localhost:8080` e mostrar erro de
   conexão — **isso é esperado** (o navegador não está na mesma máquina
   que o script). Copie o código da barra de endereço (depois de `?code=`,
   antes do `&`) e cole de volta no terminal.
4. O script confirma o blog, salva `token.json` e imprime o
   **refresh_token**. Cole esse valor no secret `BLOG_REFRESH_TOKEN`.
5. Apague `token.json` e `client_secrets.json` depois de copiar os valores.

> O token só precisa ser gerado uma vez. Ele vale até ser revogado ou ficar
> 6 meses sem uso. Se der `invalid_grant` depois, gere de novo com o app em
> Produção (passo 2) e o escopo do Blogger adicionado.

## Passo 6 — PRIMEIRA EXECUÇÃO: TESTE (obrigatório)

1. Repo → **Actions → Publish to Blogger → Run workflow** → `mode: test`.
2. Aguarde o run terminar (os logs mostram o blog e o ID do rascunho).
3. O modo `test` cria UM rascunho, confere que existe e o **APAGA** em
   seguida. Confira no Blogger → Postagens → Rascunhos que não sobrou nada.
4. Se o teste passar, o pipeline está pronto. Se falhar, veja
   "Problemas comuns" abaixo. Não rode a fila real antes do teste passar.

## Passo 7 — Publicar o primeiro artigo real

1. Escreva o artigo em Markdown e salve em `artigos/`.
2. **Passe por Humanizer + No AI Slop + originalidade — obrigatório.**
   Sem os três, NÃO entra na fila.
3. Adicione a entrada em `queue.json` (copie o exemplo, mude `id`,
   `file`, `title`, `labels`, `search_description`, `status: "pending"`
   ou `"scheduled"` com `publish_at`, e os três checks como `true`).
4. Commit + push.
5. **Actions → Publish to Blogger → Run workflow** → `mode: next`
   (ou aguarde o cron). O post aparece publicado ou agendado no Blogger.
6. **Lembrete:** ajuste a descrição de busca no Blogger (Postagens →
   artigo → Descrição de pesquisa, máx. 150 caracteres) com o texto do
   campo `search_description` — a API não preenche esse campo sozinha.

Depois disso o cron (a cada 30 min) cuida de novos itens da fila sozinho.

## Uso no dia a dia

- Escreva o artigo → checks de qualidade → salve o `.md` em `artigos/` →
  adicione a entrada em `queue.json` (status `"pending"`) → commit → aguarde
  o cron ou rode manual.
- Para agendar: `status: "scheduled"` + `publish_at`
  (ex.: `2026-12-09T12:00:00-03:00` — horário de Fortaleza).
- Para publicar só o próximo item: `mode: next`.

## Problemas comuns

| Erro | Causa provável / solução |
|---|---|
| `invalid_grant` | Token gerado com o app em "Teste" (expirou em 7 dias) ou sem o escopo do Blogger. Confira o passo 2 e gere o token de novo (passo 5). |
| `403 insufficientPermissions` / `401` | Blogger API não ativada (passo 1), escopo do Blogger fora do consentimento (passo 2) ou token gerado antes da adição do escopo. Refaça os passos 1, 2 e 5. |
| `BLOG ERRADO` | O token é de outra conta Google. Gere o token logado como `bodyjun@gmail.com` (passo 5). |
| `SEM os checks de qualidade` | O item da fila não tem os três checks como `true`. Rode Humanizer + No AI Slop + originalidade e marque os checks. |
| `Arquivo não encontrado` | O `file` do item não existe em `artigos/`. Confira o nome do arquivo no commit. |
| Workflow não dispara no cron | Cron só roda na branch padrão e pode atrasar alguns minutos. Use `Run workflow` manual se tiver pressa. |

## Segurança

- Só a API oficial do Blogger. Nada de bot, cookie ou Selenium.
- A publicação só acontece se o token for do blog Fintellect Lab
  (Blogger ID `3400170136970027436`).
- Itens `disabled`/`example` nunca são publicados. No máximo 3 artigos
  por execução.
- Secrets só vivem no GitHub (Settings → Secrets). Nunca em arquivo,
  chat ou commit.
