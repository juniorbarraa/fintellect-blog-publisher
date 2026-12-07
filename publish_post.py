#!/usr/bin/env python3
"""Publica artigos no Blogger pela API oficial (Blogger API v3).

Adaptado do padrão do uploader do YouTube (upload_video.py):
autenticação por refresh token (gerado uma vez com mint_token.py), então
nenhum navegador é necessário na hora de publicar. As credenciais vêm
SOMENTE de variáveis de ambiente — nada secreto fica neste repositório.

Variáveis de ambiente obrigatórias:
  BLOG_CLIENT_ID, BLOG_CLIENT_SECRET, BLOG_REFRESH_TOKEN
Opcional:
  EXPECTED_BLOG_ID — a publicação é recusada se o token for de outro blog.

Blog: Fintellect Lab — https://fintellectlab.blogspot.com
Blogger ID: 3400170136970027436
"""

import os

from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

BLOGGER_SCOPE = "https://www.googleapis.com/auth/blogger"
ALL_SCOPES = [BLOGGER_SCOPE]
BLOGGER_API_SERVICE_NAME = "blogger"
BLOGGER_API_VERSION = "v3"
DEFAULT_BLOG_ID = "3400170136970027436"  # Fintellect Lab


def build_credentials():
    """Cria as credenciais OAuth a partir do refresh token (env vars)."""
    client_id = os.environ.get("BLOG_CLIENT_ID")
    client_secret = os.environ.get("BLOG_CLIENT_SECRET")
    refresh_token = os.environ.get("BLOG_REFRESH_TOKEN")
    missing = [n for n, v in (("BLOG_CLIENT_ID", client_id),
                              ("BLOG_CLIENT_SECRET", client_secret),
                              ("BLOG_REFRESH_TOKEN", refresh_token)) if not v]
    if missing:
        raise SystemExit(
            "Faltam variáveis de ambiente: " + ", ".join(missing) +
            " — configure os secrets no repositório (veja README.md).")
    creds = Credentials(
        token=None,
        refresh_token=refresh_token,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=client_id,
        client_secret=client_secret,
        scopes=ALL_SCOPES,
    )
    creds.refresh(Request())
    return creds


def get_blogger_service():
    return build(BLOGGER_API_SERVICE_NAME, BLOGGER_API_VERSION,
                 credentials=build_credentials())


def assert_blog(blogger, expected_blog_id):
    """Recusa a publicação se o token não for do blog Fintellect Lab."""
    resp = blogger.blogs().get(blogId=expected_blog_id).execute()
    blog_id = resp.get("id")
    name = resp.get("name")
    url = resp.get("url")
    print(f"Blog autenticado: {name} ({blog_id}) — {url}")
    if expected_blog_id and blog_id != expected_blog_id:
        raise SystemExit(
            f"BLOG ERRADO: esperado {expected_blog_id}, "
            f"mas o token é do blog {blog_id} ({name}). Publicação cancelada.")
    return blog_id


def validate_metadata(title, content_html, labels):
    if not title or len(title) > 200:
        raise SystemExit(
            f"Título inválido ({len(title) if title else 0} caracteres, máx. 200).")
    if not content_html or not content_html.strip():
        raise SystemExit("Conteúdo vazio — nada para publicar.")
    labels = labels or []
    if len(labels) > 20:
        raise SystemExit(f"Labels demais ({len(labels)}, máx. 20).")
    return labels


def publish_post(blogger, blog_id, title, content_html, labels=None,
                 status="DRAFT", publish_at=None):
    """Publica (ou agenda) um post e devolve a resposta da API (contém 'id').

    status: "DRAFT" (rascunho), "LIVE" (publicado na hora) ou "SCHEDULED"
    (agendado — exige publish_at em ISO 8601 com fuso, ex.:
    2026-12-09T12:00:00-03:00). publish_at só vale com SCHEDULED.
    """
    labels = validate_metadata(title, content_html, labels)
    if status not in ("DRAFT", "LIVE", "SCHEDULED"):
        raise SystemExit(f"status inválido: {status} — use DRAFT, LIVE ou SCHEDULED.")
    if status == "SCHEDULED" and not publish_at:
        raise SystemExit("SCHEDULED exige publish_at (data/hora do agendamento).")
    if status != "SCHEDULED" and publish_at:
        raise SystemExit("publish_at só funciona com status=SCHEDULED.")
    body = {
        "title": title,
        "content": content_html,
        "labels": labels,
    }
    kwargs = {"blogId": blog_id, "body": body, "isDraft": status == "DRAFT"}
    if status == "SCHEDULED":
        kwargs["publishDate"] = publish_at
    elif status == "LIVE":
        kwargs["publishDate"] = None
    # A API v3 ignora publishDate em posts LIVE; em SCHEDULED ela agenda.
    if kwargs.get("publishDate") is None:
        kwargs.pop("publishDate", None)
    try:
        resp = blogger.posts().insert(**kwargs).execute()
    except HttpError as e:
        if e.resp.status in (401, 403):
            raise SystemExit(
                "Blogger API: acesso negado (401/403). Verifique se a "
                "Blogger API está ativada no projeto, se o escopo "
                "https://www.googleapis.com/auth/blogger foi incluído no "
                "consentimento e se o token foi gerado DEPOIS disso "
                "(veja SETUP-PT-BR.md, passos 1, 2 e 5).")
        raise
    return resp


def get_post(blogger, blog_id, post_id):
    # view=AUTHOR: a visão padrão (READER) só enxerga posts publicados;
    # rascunho recém-criado dá 404 sem ela.
    return blogger.posts().get(blogId=blog_id, postId=post_id,
                               view="AUTHOR").execute()


def delete_post(blogger, blog_id, post_id):
    blogger.posts().delete(blogId=blog_id, postId=post_id).execute()
