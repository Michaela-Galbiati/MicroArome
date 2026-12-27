"""Generate the self-contained MicroArome conceptual presentation."""
from html import escape
from pathlib import Path
import re
import shutil
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist"
TEMPLATE = (ROOT / "index.html").read_text(encoding="utf-8")
CONTEXTS = [
    ("ambientes", "Aromatização de ambientes", "fragrancias",
     "Uma hipótese de aplicação que preserva o foco original do projeto em aromas.",
     "Qual seria a finalidade do produto conceitual e quais limites precisariam estar claros?",
     "Quais evidências de segurança, qualidade e estabilidade seriam necessárias antes de considerar qualquer uso?",
     "Como investigar impactos e comparar alternativas sem pressupor vantagens ambientais?",
     "Não há formulação, indicação de uso, benefício de saúde ou produto disponível."),
    ("alimentos", "Contexto de alimentos", "alimentos",
     "Uma perspectiva ilustrativa para discutir requisitos de uma eventual aplicação no setor de alimentos.",
     "Qual seria a função pretendida e quais requisitos específicos precisariam ser identificados?",
     "Que evidências de segurança e adequação ao contexto seriam imprescindíveis antes de qualquer aplicação?",
     "Como contextualizar custos, insumos e impactos sem antecipar resultados?",
     "O projeto não indica consumo, ingrediente aprovado, segurança alimentar ou viabilidade comercial."),
    ("fragrancias", "Fragrâncias e cosméticos", "fragrancias",
     "Um cenário conceitual sobre comunicação e avaliação de requisitos de produtos aromáticos.",
     "Qual seria a finalidade da proposta e como delimitar sua comunicação?",
     "Que avaliação de requisitos, segurança e estabilidade seria necessária antes de formular ou comercializar um produto?",
     "Como comparar impactos e materiais apenas quando houver evidências independentes?",
     "Não há produto cosmético, aplicação na pele, indicação de formulação ou alegação de eficácia."),
]
NOTICE = '''<aside class="notice" aria-label="Escopo da proposta"><strong>Sobre este projeto</strong><p>Esta é uma apresentação de portfólio, não um produto comercial, protocolo de laboratório ou orientação de saúde. Não foram apresentados resultados experimentais neste site.</p></aside>'''
def heading(eyebrow, title, intro):
    return f'<div class="page-heading"><p class="eyebrow">{escape(eyebrow)}</p><h1>{escape(title)}</h1><p class="lead">{escape(intro)}</p></div>'

def button(item):
    return f'<label class="compare-check" hidden><input type="checkbox" data-select="{item[0]}"> Incluir {escape(item[1])} na comparação</label>'

def context_card(item):
    slug,title,category,summary,*_ = item
    return f'''<article class="card context-card" data-id="{slug}" data-category="{category}"><div class="context-visual {slug}" aria-hidden="true"><i></i><i></i><i></i></div><span class="number">{escape("Aromas e fragrâncias" if category == "fragrancias" else "Alimentos")}</span><h2>{escape(title)}</h2><p>{escape(summary)}</p><a class="text-link" href="/aplicacoes/{slug}/">Explorar contexto: {escape(title)}</a>{button(item)}</article>'''

def research():
    return f'''<section class="section">{heading("01 / CONCEITO E PESQUISA","Repensar o aproveitamento de resíduos","A proposta original relaciona os resíduos da agroindústria de frutas, os aromas frutais e a microbiologia industrial. Nesta apresentação, o tema é tratado exclusivamente em nível conceitual.")}
    <div class="split"><div class="concept-art" aria-hidden="true"><div class="concept-head">LEITURA CONCEITUAL / 03 NÍVEIS</div><span><i>01</i> IDEIA</span><span><i>02</i> QUESTÃO</span><span><i>03</i> EVIDÊNCIA</span><small>ORGANIZAÇÃO DA INFORMAÇÃO · NÃO EXPERIMENTAL</small></div><div><h2>A questão central</h2><p>Que possibilidades de pesquisa poderiam ser discutidas quando o aproveitamento de materiais agroindustriais é considerado como tema? O projeto propõe organizar essa reflexão, e não realizar ou reproduzir experimentos.</p><p>Antes de atribuir benefícios, uma proposta precisaria delimitar seu objetivo, identificar fontes e discutir os limites das evidências disponíveis.</p></div></div>
    <h2>Três níveis de leitura</h2><div class="cards"><article class="card"><span class="number">01</span><h3>Matéria-prima</h3><p>Descrever o desafio de aproveitamento de materiais, sem definir fontes, condições ou etapas de processamento.</p></article><article class="card"><span class="number">02</span><h3>Pesquisa</h3><p>Distinguir a pergunta conceitual, o que foi publicado por terceiros e o que ainda não foi demonstrado no projeto.</p></article><article class="card"><span class="number">03</span><h3>Aplicação</h3><p>Organizar questões sobre finalidade, requisitos e evidências antes de apresentar hipóteses de contexto.</p></article></div>
    <div class="page-actions"><a class="button" href="/aplicacoes/">Explorar aplicações</a><a class="text-link" href="/referencias/">Ler sobre as referências</a></div></section>{NOTICE}'''
def applications():
    return f'''<section class="section" data-view="catalog">{heading("02 / APLICAÇÕES CONCEITUAIS","Contextos de aplicação","Explore três campos ilustrativos. A existência de uma hipótese não significa que o projeto tenha validado produtos, aplicações ou benefícios.")}
    <div class="controls" hidden><label for="category">Filtrar contexto<select id="category"><option value="all">Todos os contextos</option><option value="fragrancias">Aromas e fragrâncias</option><option value="alimentos">Alimentos</option></select></label><a class="button" href="/comparar/">Comparar contextos</a></div><p id="result" role="status" aria-live="polite">3 contextos disponíveis.</p>
    <div class="cards">{''.join(context_card(t) for t in CONTEXTS)}</div></section>{NOTICE}'''
def detail(item):
    slug,title,category,summary,scope,evidence,impact,limit = item
    return f'''<article class="section"><a class="text-link" href="/aplicacoes/">Voltar aos contextos</a>{heading("02 / CONTEXTO ILUSTRATIVO",title,summary)}
    <div class="page-actions">{button(item)}<a class="button" href="/comparar/">Abrir comparação</a></div>
    <section class="detail-body"><div class="callout"><span class="number">01 / ESCOPO</span><h2>Escopo da proposta</h2><p>{escape(scope)}</p></div><div class="callout"><span class="number">02 / EVIDÊNCIAS</span><h2>Evidências e requisitos</h2><p>{escape(evidence)}</p></div><div class="callout"><span class="number">03 / IMPACTO</span><h2>Impactos e viabilidade</h2><p>{escape(impact)}</p></div><aside class="dark limit"><h2>Limites da discussão</h2><p>{escape(limit)}</p></aside></section>
    <h2>Explore outros contextos</h2><div class="cards">{''.join(context_card(t) for t in CONTEXTS if t[0] != slug)}</div></article>{NOTICE}'''
def compare():
    options = ''.join(f'<label class="compare-check"><input data-select="{t[0]}" type="checkbox" checked> {escape(t[1])}</label>' for t in CONTEXTS)
    cards = ''.join(f'''<article class="card context-card" data-id="{t[0]}"><h2>{escape(t[1])}</h2>
        <div data-lens="scope"><h3>Escopo</h3><p>{escape(t[4])}</p></div><div data-lens="evidence"><h3>Evidências</h3><p>{escape(t[5])}</p></div><div data-lens="impact"><h3>Impacto</h3><p>{escape(t[6])}</p></div><a class="text-link" href="/aplicacoes/{t[0]}/">Explorar contexto: {escape(t[1])}</a></article>''' for t in CONTEXTS)
    return f'''<section class="section" data-view="compare">{heading("03 / EXPLORADOR DE PERGUNTAS","Comparar contextos","Escolha cenários e uma perspectiva de leitura. A comparação organiza perguntas conceituais, não resultados, notas, recomendações ou rankings de segurança.")}
    <div class="compare-panel" hidden><fieldset><legend>Contextos para comparar</legend>{options}</fieldset><label for="lens">Perspectiva de leitura<select id="lens"><option value="all">Todas as perspectivas</option><option value="scope">Escopo</option><option value="evidence">Evidências</option><option value="impact">Impacto</option></select></label><button class="secondary" type="button" id="reset">Restaurar seleção</button></div>
    <p id="result" role="status" aria-live="polite">3 contextos disponíveis.</p><div class="cards">{cards}</div><div id="empty" class="callout" hidden><h2>Nenhum contexto selecionado</h2><p>Escolha um ou mais contextos para visualizar suas perguntas.</p></div>
    <p class="lead">A seleção fica apenas na sessão desta aba; não há coleta de dados, cadastro ou armazenamento permanente.</p></section>{NOTICE}'''
def challenges():
    return f'''<section class="section">{heading("04 / DESAFIOS","Perguntas ainda em aberto","A hipótese não demonstra segurança, viabilidade nem impacto ambiental. Estas são questões conceituais que um projeto futuro teria de considerar com profissionais qualificados.")}
    <div class="questions"><details><summary>Segurança e qualidade</summary><p>Quais evidências independentes e requisitos específicos seriam necessários para avaliar uma aplicação? O site não oferece validação ou recomendação de uso.</p></details><details><summary>Estabilidade e adequação</summary><p>Como discutir a adequação da proposta sem atribuir propriedades a produtos não avaliados? A formulação não é abordada aqui.</p></details><details><summary>Viabilidade e escala</summary><p>Quais informações de custos, insumos e contexto seriam necessárias para avaliar uma proposta futura, sem assumir produção ou mercado?</p></details><details><summary>Impacto ambiental</summary><p>Como evitar atribuir vantagens ambientais sem uma comparação adequada e evidências independentes sobre os impactos?</p></details><details><summary>Comunicação responsável</summary><p>Como deixar claros os limites entre uma ideia, uma referência científica externa e um resultado validado? Este projeto não apresenta resultados experimentais próprios.</p></details></div>
    <div class="page-actions"><a class="button" href="/comparar/">Comparar perguntas por contexto</a><a class="text-link" href="/referencias/">Consultar a referência original</a></div></section>{NOTICE}'''
def references():
    return f'''<section class="section">{heading("05 / REFERÊNCIAS","Leitura crítica da pesquisa","O projeto original aponta para uma publicação científica sobre aromas frutais e resíduos agroindustriais. A referência serve para contextualizar a proposta, não para validar uma aplicação do MicroArome.")}
    <article class="card reference-card"><p class="eyebrow">REFERÊNCIA BIBLIOGRÁFICA ORIGINAL</p><h2>Uenojo, M.; Pastore, G. M. (2006)</h2><p>Artigo sobre produção de aromas frutais e resíduos agroindustriais. Food Science and Technology, v. 26, n. 3.</p><p>DOI: 10.1590/S0101-20612006000300004</p><a class="text-link" href="https://doi.org/10.1590/S0101-20612006000300004">Consultar publicação original (DOI)</a></article>
    <h2>Como ler uma referência</h2><div class="cards"><article class="card"><h3>Identificar a origem</h3><p>Conferir autoria, periódico, data e finalidade da publicação.</p></article><article class="card"><h3>Delimitar o escopo</h3><p>Separar o que o estudo aborda daquilo que não estabelece ou não avalia.</p></article><article class="card"><h3>Evitar extrapolações</h3><p>Não transferir conclusões externas a um produto, projeto ou contexto sem evidências específicas.</p></article></div><p class="lead">Não reproduzimos métodos, dados experimentais, protocolos ou resultados deste artigo.</p></section>{NOTICE}'''
def about():
    return f'''<section class="section">{heading("06 / SOBRE","Uma apresentação de portfólio","MicroArome é um projeto pessoal de Michaela Galbiati, inspirado em uma proposta conceitual relacionada a aromas frutais, microbiologia industrial e reaproveitamento de materiais.")}
    <div class="cards"><article class="card"><h2>O conceito</h2><p>A versão atual organiza o conteúdo em páginas próprias, com contextos hipotéticos e questões de pesquisa em alto nível.</p></article><article class="card"><h2>O limite</h2><p>Não representa laboratório, produto comercial, resultado experimental, orientação de saúde ou protocolo técnico.</p></article><article class="card"><h2>A interface</h2><p>Apresentação estática, navegação acessível, comparação local de perguntas e ilustrações feitas em CSS. Não há cadastro ou envio de informações.</p></article></div>
    <a class="button" href="/pesquisa/">Conhecer a proposta</a></section>{NOTICE}'''
def write_page(path,title,main,active):
    html = re.sub(r"<title>.*?</title>", f"<title>{escape(title)} | MicroArome</title>", TEMPLATE)
    html = re.sub(r'<main id="content">[\s\S]*?</main>', lambda _: f'<main id="content">{main}</main>', html, count=1)
    route_class = path.replace("/", "-")
    html = html.replace('class="route-home"', f'class="route-{route_class}"', 1)
    html = html.replace(' aria-current="page"', '', 1)
    html = html.replace(f'<a href="{active}">', f'<a href="{active}" aria-current="page">', 1)
    dest = OUT / path / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for name in ("index.html","portfolio.css","app.js","favicon.svg","LICENSE","favicon.png"):
    shutil.copy2(ROOT/name, OUT/name)
for path,title,content in [("pesquisa","Pesquisa",research()),("aplicacoes","Contextos de aplicação",applications()),("comparar","Comparar contextos",compare()),("desafios","Desafios",challenges()),("referencias","Referências",references()),("sobre","Sobre",about())]:
    write_page(path,title,content,f"/{path}/")
for topic in CONTEXTS:
    write_page(f"aplicacoes/{topic[0]}",topic[1],detail(topic),"/aplicacoes/")
files=[f for f in OUT.rglob("*") if f.is_file()]
print(f"Built {len(files)} files ({sum(f.stat().st_size for f in files):,} bytes) in {OUT}")
