"""Check the manuscript, finite calculation outputs and repository manifest using this release alone."""
from pathlib import Path
import re,json,hashlib,ast

programs=Path(__file__).resolve().parent
root=programs.parent.parent
paper=root/'paper'
names=['abstract-text.tex', 'application.tex', 'band.tex', 'discussion.tex', 'family.tex', 'geometry.tex', 'introduction.tex', 'labels.tex', 'limits.tex', 'machine.tex', 'main.tex', 'random.tex', 'references.tex', 'stability.tex', 'statements.tex', 'table.tex', 'uniform.tex']
assert names==sorted(p.name for p in paper.glob('*.tex'))
texts={name:(paper/name).read_text(encoding='utf-8-sig') for name in names}
whole='\n'.join(texts.values())
main=texts['main.tex']
assert main.split('\\hypersetup')[0]=='\\pdfoutput=1\n\\newcommand{\\DoNotLoadEpstopdf}{}\n\\documentclass[11pt,a4paper]{article}\n\\usepackage[T1]{fontenc}\n\\usepackage{lmodern,amsmath,amssymb,amsthm,mathtools,mathrsfs}\n\\usepackage[margin=1.08in]{geometry}\n\\usepackage{microtype,array,booktabs,enumitem,xcolor}\n\\usepackage{tikz}\n\\usepackage[unicode,hypertexnames=false,colorlinks=true,linkcolor=blue!45!black,citecolor=blue!45!black,urlcolor=blue!45!black]{hyperref}\n\\newtheorem{theorem}{Theorem}[section]\n\\newtheorem{lemma}[theorem]{Lemma}\n\\newtheorem{proposition}[theorem]{Proposition}\n\\newtheorem{corollary}[theorem]{Corollary}\n\\newtheorem{mainthm}{Theorem}\n\\renewcommand{\\themainthm}{\\Alph{mainthm}}\n\\theoremstyle{definition}\n\\newtheorem{definition}[theorem]{Definition}\n\\theoremstyle{remark}\n\\newtheorem{remark}[theorem]{Remark}\n\\newcommand{\\Z}{\\mathbb Z}\n\\newcommand{\\N}{\\mathbb N}\n\\newcommand{\\R}{\\mathbb R}\n\\newcommand{\\E}{\\mathbb E}\n\\newcommand{\\Prob}{\\mathbb P}\n\\newcommand{\\eps}{\\varepsilon}\n\\newcommand{\\one}{\\mathbf 1}\n\\newcommand{\\cA}{\\mathcal A}\n\\newcommand{\\cH}{\\mathsf{H}}\n\\newcommand{\\cN}{\\mathsf{NH}}\n\\newcommand{\\sa}{\\mathsf a}\n\\newcommand{\\sbb}{\\mathsf b}\n\\newcommand{\\dead}{\\dagger}\n\\newcommand{\\be}{\\mathbf e}\n\\newcommand{\\Eq}{\\mathrm{Eq}}\n\\newcommand{\\Stat}{\\mathrm{Stat}}\n\\newcommand{\\Lang}{\\mathrm{Lang}}\n\\newcommand{\\osc}{\\operatorname{osc}}\n\\newcommand{\\KL}{\\operatorname{KL}}\n\\newcommand{\\Mt}{\\mathcal M_\\theta}\n\\newcommand{\\Tol}{\\mathcal T}\n\\newcommand{\\err}{\\mathrm{err}}\n\\newcommand{\\dd}{\\,\\mathrm d}\n\\numberwithin{equation}{section}\n\\setlist{nosep,leftmargin=1.7em}\n\\setcounter{tocdepth}{1}\n\\makeatletter\n\\renewcommand*\\l@section[2]{\\addvspace{.15em}\\@dottedtocline{1}{0pt}{2.4em}{\\bfseries #1}{\\bfseries #2}}\n\\makeatother\n\\setlength{\\emergencystretch}{2em}\n\\allowdisplaybreaks[1]\n\\raggedbottom\n\\clubpenalty=10000\n\\widowpenalty=10000\n\n\\newcommand{\\M}{\\mathcal M}\n\\newcommand{\\Q}{\\mathbb Q}\n\\newcommand{\\G}{\\mathcal G}\n\\newcommand{\\cV}{\\mathcal V}\n\\newcommand{\\tr}{\\operatorname{tr}}\n\\newcommand{\\HALT}{\\mathsf H}\n\\newcommand{\\coHALT}{\\mathsf {NH}}\n\\newcommand{\\diam}{\\operatorname{diam}}\n\\newcommand{\\supp}{\\operatorname{supp}}\n\\newcommand{\\spec}{\\operatorname{spec}}\n\\newcommand{\\TI}{\\mathrm{TI}}\n\n\n'
inputs=re.findall(r'\\input\{([^}]+)\}',main)
assert inputs==['abstract-text', 'introduction', 'statements', 'machine', 'table', 'geometry', 'stability', 'band', 'application', 'family', 'labels', 'uniform', 'random', 'limits', 'discussion', 'references']
assert set(x+'.tex' for x in inputs)|{'main.tex'}==set(names)
disclosure="The language models Claude Opus 5.5, Claude Fable 5.2, GPT-6.2 Sol and GPT-6.2 Astra assisted with this work; the authors take responsibility for every claim (see ``How this work was done'')."
assert disclosure in main
assert '\\footnotesize '+disclosure in main
assert len(re.findall(r'\\begin\{mainthm\}',whole))==4
numbered=r'\\begin\{(mainthm|theorem|lemma|proposition|corollary|definition|remark)\}'
expected_structure={'abstract-text.tex': [], 'application.tex': ['lemma'], 'band.tex': [], 'discussion.tex': [], 'family.tex': [], 'geometry.tex': [], 'introduction.tex': [], 'labels.tex': ['lemma'], 'limits.tex': [], 'machine.tex': ['definition', 'definition'], 'main.tex': [], 'random.tex': [], 'references.tex': [], 'stability.tex': ['lemma'], 'statements.tex': ['mainthm', 'mainthm', 'mainthm', 'mainthm'], 'table.tex': ['theorem'], 'uniform.tex': ['proposition']}
expected_labels={'abstract-text.tex': [], 'application.tex': ['sec:row', 'eq:rowtable', 'lem:island'], 'band.tex': ['sec:randomfront', 'eq:restart', 'eq:markmean', 'eq:cov', 'eq:boundary'], 'discussion.tex': ['sec:open', 'sec:reproduce'], 'family.tex': ['sec:rowhorizon'], 'geometry.tex': ['sec:designed', 'eq:eikonal', 'eq:designlimit'], 'introduction.tex': ['sec:intro', 'fig:picture'], 'labels.tex': ['sec:saturation', 'lem:growth'], 'limits.tex': ['sec:planar', 'eq:sandwich', 'eq:uh', 'eq:delta', 'eq:walk', 'eq:walkprice'], 'machine.tex': ['sec:model', 'def:omission', 'def:full'], 'main.tex': [], 'random.tex': ['sec:symmetry'], 'references.tex': [], 'stability.tex': ['sec:curvature', 'lem:curvature', 'eq:layer', 'eq:cap', 'eq:rectangle', 'eq:planes', 'eq:tubebudget'], 'statements.tex': ['sec:statements', 'thm:A', 'thm:B', 'thm:C', 'thm:D'], 'table.tex': ['sec:powers', 'thm:powers', 'eq:lane'], 'uniform.tex': ['sec:classes', 'prop:scalar']}
for name in names:
    assert re.findall(numbered,texts[name])==expected_structure[name],name
    assert re.findall(r'\\label\{([^}]+)\}',texts[name])==expected_labels[name],name
labels=re.findall(r'\\label\{([^}]+)\}',whole)
assert len(labels)==len(set(labels))
for ref in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',whole):
    assert ref in labels,ref
bibs=set(re.findall(r'\\bibitem\{([^}]+)\}',whole))
for citation in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',whole):
    for ref in citation.split(','):assert ref in bibs,ref
plain=(paper/'abstract.txt').read_text().strip()
abstract=texts['abstract-text.tex'].strip()
expected=abstract.replace('$','').replace(r'\exp(-10^{38})','exp(-10^38)').replace(r'\min(1,K\eta^{1/16})','min(1,K eta^(1/16))').replace(r'\eta','eta').replace(r'\le','<=')
assert plain==expected
assert len(plain)<=1920
assert len(abstract.split('\n\n'))==2
for token in [r'\bCORNERS\b',r'\bPACKING\b',r'\bPROVED\b',r'\bREFUTED\b']:
    assert not re.search(token,whole),token
scope=r'0<\eta\le\eta_0'
for name in ['abstract-text.tex','introduction.tex','statements.tex','limits.tex','discussion.tex']:
    assert scope in texts[name],name
assert 'neither reads nor writes another lane' in texts['uniform.tex']
assert 'same lane-isolation hypothesis applies to intermittent tests' in texts['uniform.tex']
assert r'Y=\epsilon_i(a+2b\')S'.replace("\\'", "'") in texts['stability.tex']
assert 'Stationary random omission rates;' not in texts['introduction.tex']
for doi in ['24804884','24838489']:assert '10.5281/zenodo.'+doi in texts['references.tex']
a=json.loads((programs/'engine-a.json').read_text())
b=json.loads((programs/'engine-b.json').read_text())
mismatches={key:[a.get(key),b.get(key)] for key in set(a)|set(b) if a.get(key)!=b.get(key)}
assert not mismatches,mismatches
assert a['all_assertions_passed']=='True'
# The public builder's policy is self-contained; it rejects final log defects.
builder=(paper/'build.py').read_text(encoding='utf-8')
assert 'range(1, 4)' in builder and "'-no-shell-escape'" in builder
assert r'Warning:|Overfull|Underfull|undefined references|undefined citations' in builder
assert "shutil.copy2(build / 'main.pdf', here / 'main.pdf')" in builder
assert (paper/'main.pdf').read_bytes().startswith(b'%PDF-')
for name in ['engine_a.py','engine_b.py','release_check.py']:
    tree=ast.parse((programs/name).read_text(encoding='utf-8'))
    modules={n.module.split('.')[0] for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)}
    modules.update(a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names)
    assert modules <= {'sys','os','pathlib','re','json','hashlib','ast','fractions','math','itertools'}, (name,modules)
    assert not any(isinstance(n,ast.Constant) and isinstance(n.value,(float,complex)) for n in ast.walk(tree)),name
# Only repository-relative entries are read, and every payload file is covered.
listed={}
for line in (root/'SHA256SUMS').read_text(encoding='utf-8').splitlines():
    digest,relative=line.split('  ',1)
    path=(root/relative).resolve()
    assert path.is_relative_to(root) and path.is_file(),relative
    assert relative not in listed,relative
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,relative
    listed[relative]=digest
actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file() and '.git' not in p.parts and p.name!='SHA256SUMS'}
assert actual==set(listed)
report={'result':'pass','main_theorems':4,'labels':len(labels),'bibliography_entries':len(bibs),'abstract_characters':len(plain),'exact_engine_fields':len(a),'tex_files':len(names),'theorem_numbering':'structural inventory preserved','AI_disclosure_wording':'verbatim','AI_disclosure_size':'footnotesize','preamble':'preserved','inputs':'preserved','builder_policy':'three passes; final warnings and box defects rejected','repository_files_checked':len(listed)}
print(json.dumps(report,indent=2))
print('ERRORS: 0')
