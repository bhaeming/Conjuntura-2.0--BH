# Debate: ajuste fiscal e austeridade — trilha de leitura

Montada em 02/11/2026 a partir de quatro textos-âncora (pasta 00). Viés: **M** = mainstream, **H** = heterodoxo.
Defesas da Teoria Monetária Moderna (MMT) ficaram de fora; só entram críticas a ela (pasta 06).

Legenda da coluna "Arquivo": ✔ = PDF nesta pasta · 🔗 = baixar pelo link (motivo ao lado) · 📕 = livro ou artigo pago.

## 00 · Textos-âncora (o debate de out/2026)

| Referência | Viés | Arquivo |
|---|---|---|
| IFI, *Relatório de Acompanhamento Fiscal nº 117*, 29/10/2026 | M | ✔ |
| Salto e Garrote, "Considerações técnicas sobre a proposta 2+4", Blog do IBRE, 21/09/2026 | M | ✔ (página salva em PDF) |
| Lara Resende, "Eu Acuso: uma proposta para eliminar os juros absurdos", Substack, 25/09/2026 | H | ✔ (página salva em PDF) |
| Nogueira Batista Jr., "Choque… nos outros", CartaCapital, 29/10/2026 | H | ✔ (página salva em PDF) |

Os três textos de proposta também estão em texto limpo, com link de origem, em `00 Textos-âncora/textos/` (coletados em 04/11/2026):

- [Salto e Garrote (2026) - Proposta 2+4.md](00%20Textos-âncora/textos/Salto%20e%20Garrote%20(2026)%20-%20Proposta%202+4.md): [Blog do IBRE](https://blogdoibre.fgv.br/posts/consideracoes-tecnicas-sobre-proposta-24) ([página do autor](https://blogdoibre.fgv.br/autores/felipe-salto)). Fórmulas, gráficos e Tabela 1 em `textos/figuras/`; a Tabela 1 (simulação 2+4 × Focus) está transcrita.
- [Lara Resende (2026) - Eu Acuso.md](00%20Textos-âncora/textos/Lara%20Resende%20(2026)%20-%20Eu%20Acuso.md): [A Terra é Redonda](https://aterraeredonda.com.br/eu-acuso/). O site bloqueia acesso automatizado; o texto veio da versão do Substack.
- [Nogueira Batista Jr. (2026) - Choque nos outros.md](00%20Textos-âncora/textos/Nogueira%20Batista%20Jr.%20(2026)%20-%20Choque%20nos%20outros.md): [CartaCapital](https://www.cartacapital.com.br/carta-capital/choque-nos-outros/).

Os dados usados nesses textos estão no painel `painel_fiscal/` (séries em `data/fiscal/`, atualizadas por `python src/painel_fiscal_dados.py`).

## 01 · Fundamentos: aritmética e contabilidade da dívida

| Referência | Viés | Arquivo |
|---|---|---|
| Giambiagi e Além, *Finanças Públicas: teoria e prática no Brasil* (Elsevier) | M | 📕 livro |
| Domar (1944), "The 'Burden of the Debt' and the National Income", *AER* | M | 📕 JSTOR |
| Bohn (1998), "The Behavior of U.S. Public Debt and Deficits", *QJE* | M | 📕 |
| IFI, Estudo Especial nº 18 (cenários estocásticos da dívida) | M | 🔗 [senado.leg.br](https://www2.senado.leg.br/bdsf/bitstream/handle/id/645203/EE18.pdf) — o servidor devolveu uma página no lugar do PDF; abrir no navegador |
| IFI, Nota Técnica nº 54 (sensibilidade dos cenários) | M | 🔗 [senado.leg.br](https://www2.senado.leg.br/bdsf/bitstream/handle/id/651183/NT54_Sensibilidade_cenarios_estocasticos_divida.pdf) — idem |

## 02 · Interação entre política fiscal e monetária

| Referência | Viés | Arquivo |
|---|---|---|
| Sargent e Wallace (1981), "Some Unpleasant Monetarist Arithmetic" | M | ✔ |
| Leeper (1991), "Equilibria under 'Active' and 'Passive' Monetary and Fiscal Policies", *JME* | M | 📕 |
| Woodford (1995), "Price-Level Determinacy without Control of a Monetary Aggregate" | M | ✔ (NBER w5204, digitalização) |
| Sims (2013), "Paper Money", *AER* | M | 📕 [doi](https://doi.org/10.1257/aer.103.2.563) |
| Cochrane (2023), *The Fiscal Theory of the Price Level* | M | ✔ (arquivo do site do autor) |
| Kalecki (1943), "Political Aspects of Full Employment", *Political Quarterly* | H | 📕 |
| Lerner (1943), "Functional Finance and the Federal Debt", *Social Research* — clássico keynesiano, anterior e independente da MMT | H | 📕 |
| Godley e Lavoie (2007), *Monetary Economics* | H | 📕 livro |

## 03 · Brasil: juros altos e dominância fiscal

| Referência | Viés | Arquivo |
|---|---|---|
| Lara Resende e Lopes, "Sobre as causas da recente aceleração inflacionária" (PUC-Rio TD 6, 1979; *PPE*, 1980) | H | não localizado online |
| Bresser-Pereira e Nakano (2002), "Uma estratégia de desenvolvimento com estabilidade", *REP* | H | 🔗 [site do autor](https://bresserpereira.org.br/index.php/academic-papers/7512-778) — servidor da revista não respondeu |
| Lopes (2002), "A proposta Bresser-Nakano para o futuro da política econômica" — *acréscimo: resposta a Bresser-Nakano* | M | ✔ |
| Blanchard (2004), "Fiscal Dominance and Inflation Targeting: Lessons from Brazil" | M | ✔ (NBER w10389) |
| Favero e Giavazzi (2004), "Inflation Targeting and Debt: Lessons from Brazil" | M | ✔ (NBER w10390) |
| Arida, Bacha e Lara Resende (2005), "Credit, Interest, and Jurisdictional Uncertainty" | M | ✔ (IEPE/CdG TD 2) |
| Lopes (2011), "A estabilização incompleta", em Bacha e de Bolle (orgs.), *Novos Dilemas da Política Econômica* | M/H | 📕 livro |
| Barbosa Filho (2015), "O desafio macroeconômico de 2015-2018", *REP* — *acréscimo* | H | ✔ |
| Lara Resende (2017), *Juros, Moeda e Ortodoxia* (Portfolio-Penguin) | H | 📕 livro |

## 04 · Austeridade, multiplicadores e regras fiscais

| Referência | Viés | Arquivo |
|---|---|---|
| Alesina e Ardagna (2010), "Large Changes in Fiscal Policy: Taxes versus Spending" | M | ✔ (NBER w15438) |
| Guajardo, Leigh e Pescatori (2014), "Expansionary Austerity? International Evidence", *JEEA* | M | 🔗 [FMI WP 11/158](https://www.imf.org/external/pubs/ft/wp/2011/wp11158.pdf) — o FMI bloqueia download automático; abrir no navegador |
| Blanchard e Leigh (2013), "Growth Forecast Errors and Fiscal Multipliers" | M | 🔗 [FMI WP 13/1](https://www.imf.org/external/pubs/ft/wp/2013/wp1301.pdf) — idem |
| Reinhart e Rogoff (2010), "Growth in a Time of Debt" | M | ✔ (NBER w15639) |
| Herndon, Ash e Pollin (2013), "Does High Public Debt Consistently Stifle Economic Growth?" — ler junto com o anterior | H | 🔗 [PERI](https://peri.umass.edu/publication/does-high-public-debt-consistently-stifle-economic-growth-a-critique-of-reinhart-and-rogoff/) ou [Zenodo](https://zenodo.org/records/4017423) — bloqueiam download automático |
| Alesina, Favero e Giavazzi (2019), *Austerity: When It Works and When It Doesn't* | M | 📕 livro |
| Gobetti (2015), "Ajuste fiscal no Brasil: os limites do possível", IPEA TD 2037 — *acréscimo* | H | ✔ |
| Almeida, Lisboa e Pessôa (2015), "O ajuste inevitável" | M | não localizado online |
| Rossi, Dweck e Oliveira (orgs., 2018), *Economia para poucos* / estudo "Austeridade e retrocesso" | H | 🔗 [FES Brasil](https://brasil.fes.de/detalhe/economia-pos-pandemia-pdf) — os PDFs da FES não baixaram; a página tem também *Economia pós-pandemia* (2020) |
| Carvalho (2018), *Valsa brasileira* (Todavia) | H | 📕 livro |
| Kopits e Symansky (1998), *Fiscal Policy Rules*, FMI Occasional Paper 162 | M | 🔗 site do FMI — download automático bloqueado |
| Milesi-Ferretti (2004), "Good, Bad or Ugly? On the Effects of Fiscal Rules with Creative Accounting", *Journal of Public Economics* | M | 📕 |
| Koen e van den Noord (2005), "Fiscal Gimmickry in Europe", OECD WP 417 | M | ✔ (rascunho de out/2004; [versão final](https://www.oecd.org/en/publications/fiscal-gimmickry-in-europe_237714513517.html)) |
| Eyraud et al. (2018), "Second-Generation Fiscal Rules", FMI SDN/18/04 | M | 🔗 site do FMI — download automático bloqueado |
| Mendes (2025), "Como driblar regras fiscais, e suas consequências sobre a dívida pública", Insper | M | 🔗 [repositório Insper](https://repositorio.insper.edu.br/entities/publication/12e6ecc2-79e9-455f-bcad-9fcae56db9dc) |

## 05 · Juros baixos e sustentabilidade

| Referência | Viés | Arquivo |
|---|---|---|
| Blanchard (2019), "Public Debt and Low Interest Rates" | M | ✔ (PIIE WP 19-4) |
| Blanchard (2023), *Fiscal Policy under Low Interest Rates* (MIT Press, acesso aberto) | M | 🔗 [doi](https://doi.org/10.7551/mitpress/14858.001.0001) |

## 06 · Críticas à MMT

| Referência | Viés | Arquivo |
|---|---|---|
| Palley (2015), "Money, Fiscal Policy, and Interest Rates: A Critique of Modern Monetary Theory", *Review of Political Economy* | H | ✔ (versão IMK WP 109, 2013) |
| Lavoie (2013), "The Monetary and Fiscal Nexus of Neo-Chartalism: A Friendly Critique", *Journal of Economic Issues* | H | 📕 [doi](https://doi.org/10.2753/JEI0021-3624470101) |
| Epstein (2019), *What's Wrong with Modern Money Theory?* (Palgrave) | H | 📕 livro |
| Mankiw (2020), "A Skeptic's Guide to Modern Monetary Theory", *AER P&P* | M | 🔗 site de Mankiw em Harvard — download automático bloqueado |

## 07 · Debate atual (2026)

| Referência | Viés | Arquivo |
|---|---|---|
| Araujo, Costa, Lins, Santos e de Valk (2026), "Inflation Targeting under Fiscal Fragility", *AEJ: Macroeconomics* — base da meta de 4% na proposta 2+4 | M | ✔ (versão publicada, site do autor) |
| IFI, seção "Taxa de juros real neutra e política fiscal no Brasil" (RAF 117, p. 49) | M | ✔ (no PDF da pasta 00) |
| Pires, "Meta de inflação como disciplina fiscal", Blog do IBRE | M | 🔗 Blog do IBRE |
| Gonçalves e Cavalcanti, "Juro real no Brasil: uma jabuticaba", Valor | M | 📕 Valor (assinatura) |
| Cochrane, "Reasons to Lower Rates" e "More on Lower Rates", The Grumpy Economist (set/2026) | M | 🔗 blog do autor |

## 08 · Conjuntura recente (nov/2025 a nov/2026)

Textos de conjuntura em ordem cronológica. Os de páginas web foram salvos em PDF; os nomes dos arquivos começam pela data.

| Data | Texto | Viés | Arquivo |
|---|---|---|---|
| 11/11/2025 | Alexandre Manoel, "Crônica de uma falência fiscal anunciada: sete sinais desde 2023", [Blog do IBRE](https://blogdoibre.fgv.br/posts/cronica-de-uma-falencia-fiscal-anunciada-sete-sinais-desde-2023) | M | ✔ |
| 24/02/2026 | Luiz Guilherme Schymura, "Arcabouço fiscal não deve ser substituído, mas sim aprimorado", [Carta do IBRE](https://ibre.fgv.br/blog-da-conjuntura-economica/temas/arcabouco-fiscal-nao-deve-ser-substituido-mas-sim-aprimorado) | M | ✔ |
| 25/02/2026 | Livio Ribeiro, Katherine Hennings e Matheus Rosa, "Brasil (2026): experimento monetário em meio ao ciclo eleitoral", [Blog do IBRE](https://blogdoibre.fgv.br/posts/brasil-2026-experimento-monetario-em-meio-ao-ciclo-eleitoral) | M | ✔ |
| 09/06/2026 | Alexandre Manoel, "Mudança de regime fiscal e reprecificação da curva longa no Brasil", [Blog do IBRE](https://blogdoibre.fgv.br/posts/mudanca-de-regime-fiscal-e-reprecificacao-da-curva-longa-no-brasil) | M | ✔ |
| 02/07/2026 | Tesouro Nacional, *Relatório de Projeções Fiscais 2026, 1º semestre* | M (oficial) | ✔ |
| 02/10/2026 | Juliane Furno, "A austeridade fiscal é anti desenvolvimento e está na contramão do Brasil que sonhamos", [Blog da Boitempo](https://blogdaboitempo.com.br/2026/10/02/a-austeridade-fiscal-e-anti-desenvolvimento-e-esta-na-contramao-do-brasil-que-sonhamos/) | H | ✔ |
| 08/10/2026 | Marco Cavalcanti e Sergio Fonseca Ferreira, "Panorama Fiscal: evolução recente e perspectivas", [IPEA, Carta de Conjuntura nº 72](https://www.ipea.gov.br/cartadeconjuntura/index.php/2026/10/panorama-fiscal-evolucao-recente-e-perspectivas-10/) | M (oficial) | ✔ (nota completa) |
| 15/10/2026 | Helder Lara, "Samuel Pessôa e as causas dos elevados juros no Brasil", [Substack](https://helderlara.substack.com/p/samuel-pessoa-e-as-causas-dos-elevados) — crítica à tese de Pessôa | H | ✔ |
| 27/10/2026 | Samuel Pessôa, entrevista "Lula não liga gasto público aos juros altos", [CNN Brasil](https://www.cnnbrasil.com.br/economia/money/macroeconomia/lula-nao-liga-gasto-publico-aos-juros-altos-avalia-samuel-pessoa/) | M | ✔ |
| 28/10/2026 | Lucas Marçal, "Ajuste fiscal sem redução dos juros é heresia: quem faz a dívida pública crescer?", [Hora do Povo](https://horadopovo.com.br/ajuste-fiscal-sem-reducao-dos-juros-e-heresia-quem-faz-a-divida-publica-crescer/) | H | ✔ |
| 29/10/2026 | Agência Brasil, "Economistas criticam usar corte de gastos para conter dívida pública", [reportagem](https://agenciabrasil.ebc.com.br/economia/noticia/2026-10/economistas-criticam-usar-corte-de-gastos-para-conter-divida-publica) | H (fontes ouvidas) | ✔ |
| 29/10/2026 | Mansueto Almeida, entrevista "Brasil nunca conseguirá fazer ajuste fiscal se juro real seguir entre 7% e 8% ao ano", [Estadão/O Povo](https://www.opovo.com.br/noticias/economia/2026/10/29/mansueto-brasil-nunca-conseguira-fazer-ajuste-fiscal-se-juro-real-seguir-entre-7-e-8-ao-ano.html) | M | ✔ |
| 02/11/2026 | Jornal Grande Bahia, "Economistas divergem sobre dívida pública brasileira…", [reportagem](https://jornalgrandebahia.com.br/2026/11/economistas-divergem-sobre-divida-publica-brasileira-e-apontam-juros-elevados-como-alternativa-aos-cortes-de-gastos/) | misto | ✔ |
| fev/2026 | Pessôa e Lisboa, coluna sobre a formação dos juros, *Conjuntura Econômica* (FGV), fev/2026 | M | 🔗 [PDF da revista](https://portalibre.fgv.br/sites/default/files/2026-02/conjuntura-economica-2026-02-baixa-1.pdf) — o servidor recusou a conexão segura do script |
| mai/2026 | Paulo Nogueira Batista Jr., "A política de juros do Banco Central é um desastre", [JB](https://www.jb.com.br/brasil/opiniao/artigos/2026/05/1059473-a-politica-de-juros-do-banco-central-e-um-desastre.html) | H | 🔗 a página não gerou PDF legível |
| — | "Eu acuso", [A Terra é Redonda](https://aterraeredonda.com.br/eu-acuso/) | H | 🔗 o site bloqueia acesso automatizado |

---
Referências marcadas como livro ou pagas foram citadas de memória ou a partir dos textos-âncora; confira ano, periódico e páginas antes de citar formalmente.
