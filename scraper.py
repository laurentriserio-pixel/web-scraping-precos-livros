"""
Web Scraping - Extração de preços de livros por categoria
Site: https://books.toscrape.com
(site criado especialmente para a prática de web scraping)
"""

import csv
import time
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

URL_BASE = "https://books.toscrape.com/"
ARQUIVO_CSV = "precos_livros.csv"
PAUSA = 0.5  # pausa em segundos entre as páginas, para não sobrecarregar o site
HEADERS = {"User-Agent": "Mozilla/5.0 (projeto academico de web scraping)"}


def baixar_pagina(url):
    """Acessa a página e devolve o HTML pronto para ser lido."""
    resposta = requests.get(url, headers=HEADERS, timeout=15)
    resposta.raise_for_status()
    resposta.encoding = "utf-8"
    return BeautifulSoup(resposta.text, "html.parser")


def obter_categorias():
    """Lê a lista de categorias no menu lateral do site."""
    soup = baixar_pagina(URL_BASE)
    categorias = []
    for link in soup.select("ul.nav-list ul li a"):
        nome = link.get_text(strip=True)
        url = urljoin(URL_BASE, link["href"])
        categorias.append((nome, url))
    return categorias


def converter_preco(texto):
    """Transforma o texto '£51.77' no número 51.77."""
    numeros = "".join(c for c in texto if c.isdigit() or c == ".")
    return float(numeros)


def extrair_livros_da_categoria(nome_categoria, url):
    """Percorre todas as páginas de uma categoria e coleta os livros."""
    livros = []
    while url:
        soup = baixar_pagina(url)

        for item in soup.select("article.product_pod"):
            titulo = item.h3.a["title"]
            preco = converter_preco(item.select_one("p.price_color").get_text())
            estoque = item.select_one("p.instock.availability").get_text(strip=True)
            livros.append({
                "categoria": nome_categoria,
                "titulo": titulo,
                "preco": preco,
                "disponibilidade": estoque,
            })

        # Se existir o botão "next", vai para a próxima página da categoria
        proxima = soup.select_one("li.next a")
        url = urljoin(url, proxima["href"]) if proxima else None
        time.sleep(PAUSA)

    return livros


def salvar_csv(livros):
    """Salva os dados em CSV, no formato que o Excel em português abre direto."""
    with open(ARQUIVO_CSV, "w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo, delimiter=";")
        escritor.writerow(["Categoria", "Título", "Preço (£)", "Disponibilidade"])
        for livro in livros:
            escritor.writerow([
                livro["categoria"],
                livro["titulo"],
                f"{livro['preco']:.2f}".replace(".", ","),
                livro["disponibilidade"],
            ])


def mostrar_resumo(livros):
    """Mostra um resumo dos dados coletados."""
    precos = [livro["preco"] for livro in livros]
    mais_caro = max(livros, key=lambda l: l["preco"])
    mais_barato = min(livros, key=lambda l: l["preco"])

    print("\n========== RESUMO ==========")
    print(f"Total de livros coletados: {len(livros)}")
    print(f"Preço médio: £{sum(precos) / len(precos):.2f}")
    print(f"Mais caro: {mais_caro['titulo']} (£{mais_caro['preco']:.2f})")
    print(f"Mais barato: {mais_barato['titulo']} (£{mais_barato['preco']:.2f})")

    contagem = {}
    for livro in livros:
        contagem[livro["categoria"]] = contagem.get(livro["categoria"], 0) + 1
    print("\nTop 5 categorias com mais livros:")
    for nome, qtd in sorted(contagem.items(), key=lambda x: x[1], reverse=True)[:5]:
        print(f"  {nome}: {qtd} livros")


def main():
    print("Iniciando a coleta de dados em books.toscrape.com...\n")
    categorias = obter_categorias()
    print(f"{len(categorias)} categorias encontradas.\n")

    todos_os_livros = []
    for i, (nome, url) in enumerate(categorias, start=1):
        livros = extrair_livros_da_categoria(nome, url)
        todos_os_livros.extend(livros)
        print(f"[{i}/{len(categorias)}] {nome}: {len(livros)} livros")

    salvar_csv(todos_os_livros)
    print(f"\nDados salvos no arquivo '{ARQUIVO_CSV}'.")
    mostrar_resumo(todos_os_livros)


if __name__ == "__main__":
    main()