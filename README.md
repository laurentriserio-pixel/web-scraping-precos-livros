\# Web Scraping de Preços de Livros



Projeto desenvolvido para a disciplina de Business Intelligence.



A aplicação, feita em Python, coleta automaticamente os preços dos livros do site Books to Scrape (https://books.toscrape.com), percorrendo todas as categorias e páginas, e salva os dados em um arquivo CSV.



\## O que a aplicação faz



\- Lê a lista de categorias do site

\- Coleta o título, o preço e a disponibilidade de cada livro

\- Percorre todas as páginas de cada categoria

\- Salva os dados no arquivo precos\_livros.csv

\- Mostra um resumo com o total de livros, o preço médio, o mais caro e o mais barato



\## Bibliotecas utilizadas



\- requests

\- beautifulsoup4



\## Como executar



1\. Instale as bibliotecas:

&#x20;  python -m pip install -r requirements.txt



2\. Execute o script:

&#x20;  python scraper.py



\## Questões éticas



O site Books to Scrape foi criado especialmente para a prática de web scraping, e os preços são fictícios. Mesmo assim, o script faz uma pausa entre as páginas para não sobrecarregar o servidor.



\## Resultados



\- 1000 livros coletados em 50 categorias

\- Preço médio: £35,07

