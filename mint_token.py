#!/usr/bin/env python3
"""Gera o refresh token do Blogger UMA vez (passo manual, com navegador).

IMPORTANTE — faça nesta ordem, senão o token não serve ou expira em 7 dias:
  1. No Google Cloud (projeto ringed-tuner-517018-h5), a API do Blogger
     precisa estar ATIVADA e o escopo do Blogger precisa estar na tela de
     consentimento OAuth (veja SETUP-PT-BR.md, passos 1 e 2).
  2. A tela de consentimento precisa estar PUBLICADA (Produção) ANTES de
     rodar este script.
  3. Reuse o MESMO cliente OAuth "App para computador" do uploader do
     YouTube (client_secrets.json) — não crie outro.

Uso:
  python3 mint_token.py --client-secrets client_secrets.json

  O script imprime um link. Abra no navegador, entre com a conta dona do
  blog (bodyjun@gmail.com — owner do Blogger; fintellectlab@gmail.com é
  Admin e também funciona se tiver acesso), escolha a conta e clique em
  Permitir. O navegador vai tentar abrir http://localhost:8080 e mostrar
  "não foi possível conectar" — ISSO É ESPERADO. Copie o código que aparece
  na barra de endereço, depois de "?code=", e cole de volta no terminal.

  O script salva token.json (chmod 600) e imprime o refresh_token.
  Cole esse valor no secret BLOG_REFRESH_TOKEN do GitHub.
  NUNCA commite token.json nem cole o token em chat ou arquivo público.
"""

import argparse
import json
import os
import sys

from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from publish_post import ALL_SCOPES, DEFAULT_BLOG_ID

REDIRECT_URI = "http://localhost:8080"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--client-secrets", default="client_secrets.json")
    parser.add_argument("--token-file", default="token.json")
    args = parser.parse_args()

    if not os.path.exists(args.client_secrets):
        sys.exit(f"Arquivo não encontrado: {args.client_secrets}\n"
                 "Baixe o JSON do cliente OAuth no Google Cloud e salve com esse nome.")

    flow = InstalledAppFlow.from_client_secrets_file(
        args.client_secrets, scopes=ALL_SCOPES)
    flow.redirect_uri = REDIRECT_URI
    auth_url, _ = flow.authorization_url(
        access_type="offline", prompt="consent")
    print("\n1) Abra este link no navegador (conta dona do blog):\n")
    print(f"   {auth_url}\n")
    print("2) Escolha a conta do blog e clique em Permitir.")
    print("3) O navegador vai mostrar erro de conexão com localhost — é esperado.")
    print("   Copie o código da barra de endereço (depois de '?code=' e antes de '&').\n")
    code = input("Cole o código aqui: ").strip()
    if not code:
        sys.exit("Nenhum código informado. Rode de novo.")
    flow.fetch_token(code=code)
    creds = flow.credentials
    if not creds.refresh_token:
        sys.exit("O Google não devolveu refresh_token. Tente de novo e confira "
                 "se a tela de consentimento está PUBLICADA (Produção).")

    with open(args.token_file, "w", encoding="utf-8") as f:
        f.write(creds.to_json())
    os.chmod(args.token_file, 0o600)

    # Confirma que o token enxerga o blog certo.
    blogger = build("blogger", "v3", credentials=creds)
    resp = blogger.blogs().get(blogId=DEFAULT_BLOG_ID).execute()
    print(f"\nBlog confirmado: {resp.get('name')} ({resp.get('id')}) — {resp.get('url')}")

    print("\nToken salvo em token.json (NÃO commite este arquivo).")
    print("Cole o valor abaixo no secret BLOG_REFRESH_TOKEN do GitHub:\n")
    print(creds.refresh_token)
    print("\nDepois apague token.json e client_secrets.json deste computador.")


if __name__ == "__main__":
    main()
