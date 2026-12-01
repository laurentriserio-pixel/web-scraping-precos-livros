<h1>Web Scraping de Preços de Livros</h1>

<p>Projeto desenvolvido para a disciplina de Business Intelligence.</p>

<p>A aplicação, feita em Python, coleta automaticamente os preços dos livros do site <a href="https://books.toscrape.com">Books to Scrape</a>, percorrendo todas as categorias e páginas, e salva os dados em um arquivo CSV.</p>

<h2>O que a aplicação faz</h2>
<ul>
<li>Lê a lista de categorias do site</li>
<li>Coleta o título, o preço e a disponibilidade de cada livro</li>
<li>Percorre todas as páginas de cada categoria</li>
<li>Salva os dados no arquivo precos_livros.csv</li>
<li>Mostra um resumo com o total de livros, o preço médio, o mais caro e o mais barato</li>
</ul>

<h2>Bibliotecas utilizadas</h2>
<ul>
<li>requests</li>
<li>beautifulsoup4</li>
</ul>

<h2>Como executar</h2>
<p>1. Instale as bibliotecas:</p>
<pre>python -m pip install -r requirements.txt</pre>
<p>2. Execute o script:</p>
<pre>python scraper.py</pre>

<h2>Questões éticas</h2>
<p>O site Books to Scrape foi criado especialmente para a prática de web scraping, e os preços são fictícios. Mesmo assim, o script faz uma pausa entre as páginas para não sobrecarregar o servidor.</p>

<h2>Resultados</h2>
<ul>
<li>1000 livros coletados em 50 categorias</li>
<li>Preço médio: £35,07</li>
</ul>
