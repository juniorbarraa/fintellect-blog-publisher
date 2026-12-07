#!/usr/bin/env python3
"""Publica os artigos da fila (queue.json) no blog Fintellect Lab pela
API oficial do Blogger (v3).

Modos:
  test — cria UM post de teste como RASCUNHO, confere que existe e o
         APAGA em seguida (não toca na fila)
  next — publica o próximo item pendente da fila (padrão)
  all  — publica todos os itens pendentes, em ordem

Os artigos ficam em arquivos Markdown dentro do próprio repo (pasta
artigos/). O script converte Markdown -> HTML (pacote `markdown`) e
publica via posts.insert, como LIVE ou SCHEDULED (agendado).

REGRA PERMANENTE (Junior, 2026-12-07) — NÃO PULAR:
  Todo artigo só entra na fila DEPOIS de passar por Humanizer
  (~/workspace/repos/humanizer) + No AI Slop (~/workspace/repos/no-ai-slop)
  + checagem de originalidade. O script IMPÕE isso: cada item precisa ter
  "checks": {"humanizer": true, "no_ai_slop": true, "originality": true}.
  Sem os três true, o item é recusado. Este publisher move texto para o
  Blogger; ele NÃO certifica qualidade.

Segurança (nunca mudar sem revisar):
  - a publicação só acontece se o token for do blog EXPECTED_BLOG_ID;
  - itens "disabled"/"example" nunca são publicados (só "pending");
  - no máximo 3 artigos por execução;
  - sem token/secrets, o script se recusa a publicar (só --dry-run funciona).
"""

import argparse
import json
import os
import sys
import time
from datetime import datetime, timezone

import markdown
from googleapiclient.discovery import build

from publish_post import (ALL_SCOPES, DEFAULT_BLOG_ID, build_credentials,
                          assert_blog, publish_post, get_post, delete_post)

MAX_PER_RUN = 3
DEFAULT_QUEUE = "queue.json"
EXPECTED_BLOG_ID = "3400170136970027436"  # Fintellect Lab
BLOG_URL = "https://fintellectlab.blogspot.com"


def load_queue(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_queue(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def parse_publish_at(value):
    """Valida o publish_at (ISO 8601 com fuso). Devolve o valor original."""
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        raise SystemExit(
            f"publish_at inválido: {value} — use ISO 8601 com fuso, "
            "ex.: 2026-12-09T12:00:00-03:00")
    if dt.tzinfo is None:
        raise SystemExit(
            f"publish_at sem fuso horário: {value} — inclua o fuso (-03:00).")
    return value


def validate_item(item, defaults=None, repo_root="."):
    required = ["id", "file", "title"]
    missing = [k for k in required if not item.get(k)]
    if missing:
        raise SystemExit(
            f"Item da fila incompleto ({item.get('id', '?')}): faltam {missing}")
    if item.get("status") in ("disabled", "example"):
        return  # item de exemplo: nunca é validado para publicar
    # REGRA PERMANENTE: os três checks de qualidade são obrigatórios.
    checks = item.get("checks") or {}
    failed = [k for k in ("humanizer", "no_ai_slop", "originality")
              if checks.get(k) is not True]
    if failed:
        raise SystemExit(
            f"Item {item['id']} SEM os checks de qualidade: faltam {failed}. "
            "Rode Humanizer + No AI Slop + originalidade ANTES de colocar "
            "na fila (veja README.md). Publicação recusada.")
    path = os.path.join(repo_root, item["file"])
    if not os.path.exists(path):
        raise SystemExit(f"Item {item['id']}: arquivo não encontrado: {path}")
    if item.get("publish_at"):
        parse_publish_at(item["publish_at"])
    if item.get("status") == "scheduled" and not item.get("publish_at"):
        raise SystemExit(
            f"Item {item['id']}: status scheduled exige publish_at.")
    if len(item["title"]) > 200:
        raise SystemExit(f"Item {item['id']}: título acima de 200 caracteres.")


def md_to_html(md_path):
    """Converte o Markdown do artigo para o HTML que o Blogger recebe."""
    with open(md_path, encoding="utf-8") as f:
        text = f.read()
    if not text.strip():
        raise SystemExit(f"Artigo vazio: {md_path}")
    return markdown.markdown(text, extensions=["extra", "sane_lists"])


def process_item(blogger, blog_id, item, defaults, repo_root="."):
    validate_item(item, defaults, repo_root)
    md_path = os.path.join(repo_root, item["file"])
    html = md_to_html(md_path)
    status = item.get("status", "live")
    publish_at = parse_publish_at(item.get("publish_at"))
    if status == "pending":
        status = "live"  # pendente sem agendamento = publica na hora
    labels = item.get("labels") or (defaults or {}).get("labels", [])
    resp = publish_post(
        blogger, blog_id,
        title=item["title"],
        content_html=html,
        labels=labels,
        status="SCHEDULED" if status == "scheduled" else "LIVE",
        publish_at=publish_at,
    )
    post_id = resp["id"]
    post_url = resp.get("url", "")
    item["status"] = "done"
    item["post_id"] = post_id
    item["post_url"] = post_url
    item["published_at"] = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    print(f"OK: {item['id']} -> {post_url or post_id}")
    if item.get("search_description"):
        print("  LEMBRETE: a descrição de busca (máx. 150 caracteres) não vai "
              "pela API — ajuste no Blogger (Postagens → artigo → "
              "Descrição de pesquisa): "
              f"\"{item['search_description']}\"")
    return post_id


def test_publish(blogger, blog_id):
    """Cria um rascunho de teste, confere e APAGA. Não toca na fila."""
    resp = publish_post(
        blogger, blog_id,
        title="TESTE — pipeline do blog (apagar depois)",
        content_html="<p>Post de teste do pipeline automático. Pode apagar.</p>",
        labels=["teste"], status="DRAFT")
    post_id = resp["id"]
    print(f"Rascunho de teste criado: {post_id}")
    try:
        # A leitura logo após a criação pode dar 404 (propagação do Blogger).
        got = None
        last_err = None
        for attempt in range(1, 4):
            try:
                got = get_post(blogger, blog_id, post_id)
                break
            except Exception as e:  # noqa: BLE001 — tenta de novo; o erro final é re-levantado
                last_err = e
                print(f"Tentativa {attempt}/3 de leitura falhou ({e}); aguardando 5s...")
                time.sleep(5)
        if got is None:
            raise last_err
        print(f"Confirmado como rascunho: status={got.get('status')}, "
              f"título={got.get('title')!r}")
    finally:
        # Apaga mesmo se a confirmação falhar: nunca deixa rascunho órfão.
        delete_post(blogger, blog_id, post_id)
        print("Rascunho de teste APAGADO. Pipeline OK — pode usar a fila real.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["test", "next", "all"], default="next")
    parser.add_argument("--queue", default=DEFAULT_QUEUE)
    parser.add_argument("--dry-run", action="store_true",
                        help="só valida a fila e mostra o plano, sem rede")
    args = parser.parse_args()

    repo_root = os.path.dirname(os.path.abspath(args.queue))
    data = load_queue(args.queue)
    defaults = data.get("defaults", {})
    items = data.get("items", [])
    expected_blog = os.environ.get(
        "EXPECTED_BLOG_ID",
        data.get("blog", {}).get("id", EXPECTED_BLOG_ID))

    if args.dry_run:
        print(f"Fila: {args.queue} — {len(items)} item(ns), blog {expected_blog}")
        for item in items:
            validate_item(item, defaults, repo_root)
            st = item.get("status")
            if st in ("disabled", "example"):
                print(f"  [exemplo — nunca publica] {item['id']}: "
                      f"\"{item['title']}\"")
                continue
            print(f"  [{st}] {item['id']}: \"{item['title']}\" "
                  f"arquivo={item.get('file')} publish_at={item.get('publish_at')} "
                  f"labels={item.get('labels') or defaults.get('labels', [])}")
        print("DRY-RUN OK — fila válida, nada foi enviado.")
        return

    creds = build_credentials()
    blogger = build("blogger", "v3", credentials=creds)
    assert_blog(blogger, expected_blog)

    if args.mode == "test":
        test_publish(blogger, expected_blog)
        return

    pending = [i for i in items if i.get("status") in ("pending", "scheduled")]
    if not pending:
        print("Nada pendente na fila.")
        return
    todo = pending if args.mode == "all" else pending[:1]
    if len(todo) > MAX_PER_RUN:
        todo = todo[:MAX_PER_RUN]
    print(f"Modo {args.mode}: {len(todo)} artigo(s) desta vez.")
    for item in todo:
        process_item(blogger, expected_blog, item, defaults, repo_root)
        save_queue(args.queue, data)  # salva após cada sucesso
    print("Fila atualizada e salva.")


if __name__ == "__main__":
    main()
