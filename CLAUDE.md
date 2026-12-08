# Site da Liga Financeira Facamp

Site institucional da Liga Financeira Facamp, entidade estudantil da FACAMP. Os visitantes são alunos interessados em mercado financeiro. O site é em português e fica em GitHub Pages: https://victorusberti.github.io/liga_financeira_site/

Mais de uma pessoa edita este site, cada uma com o próprio Claude. **Antes de mudar qualquer coisa, rode `git pull origin main`**, para não apagar o trabalho do outro.

## Como o site é feito
- Arquivo único: `index.html`, com HTML, CSS e JS puros, sem build e sem framework.
- Navegação por hash. Cada seção do HTML tem `data-page="..."` e o JS mostra só a página ativa:
  - `#inicio`
  - `#membros`
  - `#atuacao` ("O que nós fazemos?")
  - `#morning-call` (aparece como "Nota Diária | Liga Financeira")
  - `#calendario`
  - `#contato`
- Os textos e dados ficam em arrays/objetos no `<script>`, por exemplo `altaGestao`, `gestao`, `equipe`, `pilares`, `jornada`, `mvo`, `galeria`, `estruturaCaixas`, `eventos` e `redes`. Para mudar conteúdo, prefira editar esses dados a editar o HTML.
- O CSS novo entra no fim do `<style>`, em blocos com um comentário de versão, por exemplo `/* v68: ... */`. Atenção à especificidade: uma regra nova não pode anular um `:hover` ou uma classe de estado (`.foco`, `.vis`).
- A animação de entrada usa as classes `.mov`, `.rv` e `.vis`, ativadas por IntersectionObserver. A lista de grupos animados é `gruposMov`. Não crie `const` com nome que já existe no script: uma colisão (`grupos`) já quebrou o site inteiro.
- Imagens:
  - fotos em `fotos/`, vídeos em `videos/`;
  - não recomprima as fotos de capa;
  - `[hidden]` tem `display:none!important` de propósito.

## Identidade visual
- Cores:
  - verde-petróleo `#154C4D` (base);
  - verde-lima `#7CB33B` (destaque);
  - branco.
- Fontes: Montserrat nos títulos, Inter no texto (Google Fonts).
- O site tem **modo claro e modo escuro** (`light-dark()`). Toda mudança precisa funcionar e ser testada **nos dois**, e também no celular (~390px).
- Nada com "cara de IA":
  - sem grades de cards iguais;
  - sem ícones genéricos;
  - sem badges numerados decorativos.
  
  Prefira tipografia, réguas e espaço.
- Textos em tom humano e direto, falando com o aluno ("você").

## Automações — não quebrar
- `.github/workflows/cotacoes.yml` com `scripts/cotacoes.py` atualizam `cotacoes.json`, que alimenta a faixa de cotações.
- `morning-calls/acervo.json` e os PDFs em `morning-calls/` são publicados todo dia útil por uma tarefa automática.
  - Não renomeie essa pasta nem o hash `#morning-call`.
  - Não mude o formato `[{data, manchete, arquivo}]`.

## Publicar
- O GitHub Pages publica a branch `main` automaticamente em 1 a 2 minutos. Um commit na `main` vai direto para o ar.
- Se não tiver certeza de uma mudança, abra uma branch e um pull request para o Victor aprovar.
