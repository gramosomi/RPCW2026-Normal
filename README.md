By: Miguel Gramoso (a100835)


# 🦊🐦‍⬛🧀 Exercício 1: Ontologia da Fábula "A Raposa e o Corvo"



## 🧠 Processo Lógico de Desenvolvimento

A resolução deste exercício foi dividida em três fases principais: Modelação, Instanciação e Interrogação.

### 1. Modelação da Ontologia Base (`fabula.ttl`)
O primeiro passo consistiu na leitura do texto para identificar e abstrair os conceitos fundamentais da narrativa.

* **Classes Definidas:** Criou-se uma taxonomia lógica. `Corvo` e `Raposa` são subclasses de `Animal` (que herda de `Personagem`). Criaram-se também classes para `Objeto` (`Alimento`, `Planta`) e `EstadoPsicologico` (`Sentimento`, `Caracteristica`).
* **Data Properties (Atributos):** Propriedades para armazenar texto (strings), como o `:nome` de uma personagem, uma `:descricao` genérica.
* **Object Properties (Relações):** Criação das pontes semânticas que dão vida à história. Exemplos incluem `:possui` (para a relação com o queijo), `:localizadoEm` (para a posição na árvore), e `:interageCom` (para o diálogo/engano entre as personagens).

### 2. Instanciação (A História)

* Foram criados os indivíduos (ex: `:IndividuoCorvo`, `:IndividuoRaposa`, `:Queijo`, `:ArvoreAlta`).
* Estabeleceram-se as ligações que representam a história: o Corvo localizado no ramo possuía o queijo inicialmente, sentindo vaidade; a Raposa, usando a sua astúcia, interagiu com o Corvo e acabou por possuir o queijo.

### 3. Interrogação Semântica com SPARQL
Com a ontologia estruturada, formulou-se um conjunto de queries (guardadas em `queries.txt`) para atuar como perguntas diretas à base de conhecimento, validando se a máquina consegue "compreender" a história modelada (ex: descobrir que personagem enganou o corvo recuperando a relação de interação).

---





# 🎲 Exercício 2: Ontologia de Jogos de Tabuleiro Modernos

Este repositório documenta a resolução do Exercício 2, focado na construção, povoamento e exploração de uma ontologia OWL sobre o domínio de Jogos de Tabuleiro Modernos, utilizando Web Semântica.


---

## 🧠 Processo Lógico de Desenvolvimento

A resolução foi dividida em quatro fases principais:

### 1. Modelação da Ontologia Base (`boardgames_base.ttl`)
O primeiro passo foi analisar os datasets fornecidos (`jogos.json`, `autores.json`, `editoras.json`, `mecanicas.json`, `premios.json`) para extrair os conceitos principais do domínio.

* **Classes Definidas:** `Game`, `Designer`, `Publisher`, `Mechanic`, e `Award`.
* **Data Properties (Atributos):** Mapeamento direto das chaves simples dos JSONs para tipos de dados (ex: `name` (string), `minPlayers` (integer), `year` (integer)).
* **Object Properties (Relações):** Criação das pontes entre as diferentes classes. Por exemplo, os autores listam os jogos que desenharam no array `designedGames`. Para isto, criou-se a relação `designedGame` (Domínio: `Designer`, Contradomínio: `Game`).

### 2. Povoamento Automático (`populate.py`)
Dado o volume de dados nos ficheiros JSON, a criação manual de indivíduos na ontologia seria propensa a erros e ineficiente.

Para cada entrada num ficheiro JSON, o script escreve uma nova declaração em sintaxe Turtle (`.ttl`), instanciando um indivíduo da respetiva Classe e preenchendo os seus atributos e relações.

O script funde a estrutura base com os novos indivíduos gerados e produz o ficheiro final `boardgames_ind.ttl`, pronto a ser importado para o GraphDB.

### 3. Interrogação Semântica com SPARQL
Com a ontologia importada no GraphDB, formulou-se um conjunto de queries (`sparql.txt`) para validar a modelação


## 🚀 Como Executar

1.  **Gerar a Ontologia Povoada:**
    * Garante que os 5 ficheiros JSON estão no mesmo diretório do script.
    * Executa `python populate.py`.
    * O ficheiro `boardgames_ind.ttl` será gerado.
2.  **Carregar no GraphDB:**
    * Abre o GraphDB e cria um novo repositório (com suporte a inferência OWL, ex: OWL-Horst ou RDFS-Plus).
    * Importa o ficheiro `boardgames_ind.ttl`.
3.  **Executar Queries:**
    * Abre a aba SPARQL no GraphDB.
    * Copia e cola as queries disponíveis no ficheiro `sparql.txt` individualmente para observar os resultados e a inferência de novos triplos.