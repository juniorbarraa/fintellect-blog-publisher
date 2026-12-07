# EXEMPLO — não publicar

Este arquivo é só um modelo de como um artigo entra na fila. Ele existe
para o `--dry-run` ter o que validar. O item correspondente em
`queue.json` está com `"status": "disabled"` e o runner **nunca** o publica.

## Como entra um artigo real na fila

1. Escreva o artigo em Markdown e salve aqui, em `artigos/`, com um nome
   claro (ex.: `artigo-03-mercado-caiu-o-que-fazer.md`).
2. **Antes de qualquer coisa**, passe o texto por Humanizer
   (`~/workspace/repos/humanizer`) + No AI Slop
   (`~/workspace/repos/no-ai-slop`) + checagem de originalidade.
   Sem os três, o artigo NÃO entra na fila — o script recusa publicar.
3. Adicione uma entrada em `queue.json` copiando a estrutura do exemplo:
   `id`, `file`, `title`, `labels`, `search_description` (máx. 150
   caracteres — vai no campo "Descrição de pesquisa" do Blogger, que a API
   não preenche sozinha), `status` (`pending` = publica na hora,
   `scheduled` = agenda com `publish_at`) e os três checks como `true`.
4. Commit + push. O cron do GitHub Actions publica sozinho, ou rode manual
   em Actions → Publish to Blogger → Run workflow.
