# Arps-TCN: previsão de produção de petróleo por aprendizado residual

Código da dissertação de mestrado **"Modelagem Híbrida por Aprendizado Residual para Previsão de Produção de Petróleo: Integração do Modelo de Arps com Temporal Convolutional Networks"** (Departamento de Informática, PUC-Rio, 2026).

- **Autora:** Roberta Gomes de Souza Netto
- **Orientador:** Prof. José Alberto Rodrigues Pereira Sardinha
- **Coorientador:** Prof. Marco Antonio Casanova

## Sobre o projeto

A curva de declínio de Arps representa a tendência da produção de um poço. Uma rede neural aprende apenas o resíduo, isto é, a diferença entre a produção observada e a curva:

```
Produção(t) = Arps(t) + TCN(Resíduo(t))
```

São comparados quatro modelos, com dados públicos da ANP de poços marítimos da Bacia de Campos (2005 a 2025):

| Modelo | Descrição |
| --- | --- |
| Arps | Extrapolação da curva de declínio, sem rede neural |
| TCN | Rede que prevê a vazão diretamente, sem o Arps |
| Arps-LSTM | Arps + correção prevista por uma LSTM |
| Arps-TCN | Arps + correção prevista por uma TCN |

As redes recebem 24 meses de histórico e preveem os 12 meses seguintes. A avaliação usa validação cruzada agrupada por poço (5 grupos, 3 sementes), de modo que os poços de teste nunca são vistos no treinamento.

## Resultados

Média ± desvio padrão das 15 rodadas nos poços de teste (594 poços):

| Modelo | WAPE (%) | MAE (bbl/dia) | RMSE (bbl/dia) |
| --- | --- | --- | --- |
| Arps | 26,47 ± 0,80 | 604,8 ± 56,1 | 1.087,1 ± 97,7 |
| TCN | 24,15 ± 0,96 | 551,9 ± 53,3 | **993,7 ± 88,7** |
| Arps-LSTM | 23,74 ± 0,89 | 542,4 ± 50,3 | 994,3 ± 87,3 |
| Arps-TCN | **23,45 ± 0,78** | **535,8 ± 49,7** | 998,4 ± 94,3 |

O Arps-TCN errou menos que o Arps em 80,5% dos poços. A diferença em relação ao Arps-LSTM é pequena, embora estatisticamente significativa (p = 0,04, Wilcoxon com correção de Holm). Os resultados valem para a Bacia de Campos e o horizonte de 12 meses.

## Estrutura do repositório

| Arquivo | Conteúdo |
| --- | --- |
| `Principal.ipynb` | Pipeline completo: tratamento dos dados, modelos, avaliação e figuras |
| `consolidar.py` | Reúne as planilhas da ANP em um único arquivo (`res.csv`) |
| `requirements.txt` | Bibliotecas e versões |
| `resultados/` | Tabelas geradas pelo notebook |

## Como executar

Requer Python 3.12.

**1. Baixe o código e instale as bibliotecas**

```bash
git clone https://github.com/robertanetto/arps-tcn.git
cd arps-tcn
pip install -r requirements.txt
```

**2. Baixe os dados**

Baixe as planilhas da ANP no [Google Drive](https://drive.google.com/file/d/1LXyoYP7w2Aq1csWkk46o6lAP45o2b5Jx/view?usp=drive_link) e extraia a pasta `dados_originais` **ao lado** da pasta do repositório, e não dentro dela:

```
├── dados_originais/
│   ├── 2005/
│   ├── ...
│   └── 2025/
└── arps-tcn/
```

Sem a pasta `dados_originais` nesse lugar, o notebook para na primeira célula.

**3. Execute o notebook**

```bash
jupyter notebook Principal.ipynb
```

Execute todas as células em ordem. O `consolidar.py` reúne as planilhas e gera o `res.csv` (249.657 registros), usado no restante do notebook.

A busca de hiperparâmetros e a validação cruzada levaram cerca de 60 minutos em um computador pessoal com Windows.

**Para rodar só a modelagem (Parte II):** execute as células da etapa 0 e siga a partir de "PARTE II". É necessário o arquivo `resultados/dados_tratados_Campos.csv`, gerado pela Parte I, e a pasta `dados_originais` precisa existir, mesmo que vazia. Nesse caso, o Apêndice A não separa os poços que já produziam em janeiro de 2005.

## Dados

Fonte: ANP, [Produção de Petróleo e Gás Natural por Poço](https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco), dados abertos, janeiro de 2005 a dezembro de 2025.

As planilhas usadas neste trabalho estão no Google Drive (link em [Como executar](#como-executar)).

São lidas apenas as planilhas `.xlsx` com "mar" no nome (poços marítimos). A pasta `consolidados/` guarda o resultado de cada ano; apague-a para refazer tudo do início.

## Reprodutibilidade

As sementes são fixas e as operações do TensorFlow são determinísticas. Duas execuções completas na mesma máquina deram resultados idênticos. Em outra máquina, com outras versões ou em GPU, os números podem variar um pouco. Os parâmetros e as versões ficam gravados em `resultados/config.json`.

## Uso de inteligência artificial

Ferramentas de IA generativa (Claude, da Anthropic, e ChatGPT, da OpenAI) foram usadas como apoio na implementação de funções específicas e na revisão do código. O código foi revisado, testado e validado pela autora. A declaração completa está na dissertação.

## Como citar

```bibtex
@mastersthesis{netto2026arpstcn,
  author  = {Netto, Roberta Gomes de Souza},
  title   = {Modelagem Híbrida por Aprendizado Residual para Previsão de Produção de Petróleo: Integração do Modelo de Arps com Temporal Convolutional Networks},
  school  = {Pontifícia Universidade Católica do Rio de Janeiro},
  address = {Rio de Janeiro},
  year    = {2026},
  type    = {Dissertação de Mestrado}
}
```
