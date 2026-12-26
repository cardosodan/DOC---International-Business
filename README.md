# DOC International Business — Site Institucional

Site institucional estático para a **DOC International Business Ltda.**,
consultoria e assessoria em comércio exterior (importação, exportação e
outsourcing de operações internacionais).

**Stack:** HTML + CSS + JavaScript puro. Sem build, sem framework, sem
dependência nenhuma pra instalar. 100% estático — funciona em qualquer
hospedagem, inclusive as gratuitas (Netlify, Vercel, GitHub Pages).

---

## Por que uma página só (com âncoras)?

Uma `index.html` só, com seções navegadas por âncoras (`#sobre`,
`#servicos`, `#como-funciona`, `#logistica`, `#mercados`,
`#duvidas`, `#contato`), em vez
de páginas separadas por assunto. Motivos:

- **O visitante-alvo (decisor de compras/operações de outra empresa) quer
  entender a oferta inteira rápido**, sem navegar entre páginas — rolar e
  ver "quem é, onde atua, o que faz, como falar com alguém" em uma sequência
  só é o padrão que mais converte para esse tipo de site institucional B2B.
- **O botão de WhatsApp e o menu ficam sempre a um scroll de distância**,
  não importa em qual seção o visitante esteja.
- **Menos arquivos, menos chance de inconsistência** entre menu/rodapé/SEO
  duplicados em várias páginas.
- Nada impede adicionar páginas extras depois (ex: uma página de Política de
  Privacidade, ou uma página por serviço) — é só criar `outra-pagina.html`
  ao lado do `index.html`; a estrutura atual não bloqueia isso.

---

## Estrutura de pastas

```
├── index.html            → todo o conteúdo (seções comentadas)
├── css/style.css         → todo o visual; variáveis no topo
├── js/main.js            → menu, formulário, mapa, botão flutuante
├── fonts/                → Archivo e Montserrat, só na logo (licença OFL)
└── images/
    ├── logo-marca.svg, logo-marca-branca.svg → logo redesenhada em vetor
    ├── logo-marca.png         → recorte original do cartão (referência)
    ├── real/                  → cenas realistas (as que o site usa):
    │                            geradas por IA
    ├── aguas*.svg, navio.svg, aviao.svg, caminhao.svg, trem.svg
    │                          → versão em desenho, guardada para voltar atrás
    ├── favicon*.png, apple-touch-icon.png, og-image.jpg
    └── flags/                 → bandeiras (flag-icons, licença MIT)
```

## A ideia do visual

- **Sóbrio e reto.** Cantos retos (`--canto`, 2px), linhas finas e tudo
  alinhado na grade. A única forma arredondada é a logo.
- **Cor contida.** Azul-marinho, branco e cinza. O dourado fica em botões,
  números e fios. A foto do Encontro das Águas, no início, traz as duas cores
  da marca.
- As cenas de `images/real/` são imagens geradas por IA no Canva da conta do
  dono do site, exportadas em JPG, qualidade 100, `export_quality: pro` (a
  exportação comum sai borrada). Nenhuma é foto de operação real da DOC.
  Os quatro transportes são recortes 16:9 de 960px (`*-960.webp`); as versões
  largas, em 2880px, estão no commit `f63e9f4`.
  As versões 3D (Blender, pasta `ferramentas/cenas-3d/`) estão no commit
  `d77b50b`.
  Para voltar aos desenhos, recupere o `index.html` e o `css/style.css` do
  commit `272fdaa`.
- O mapa usa dados do Natural Earth (domínio
  público).

---

## 1. Como abrir e testar localmente

Não precisa instalar nada.

### Opção A — abrir direto (mais simples)

Dê duplo clique no arquivo `index.html`. Ele abre no seu navegador padrão e
funciona 100% (é só HTML/CSS/JS, sem chamadas de servidor).

### Opção B — servidor local (recomendado antes de publicar)

```powershell
cd caminho\para\doc-international-business
python -m http.server 8000
```

Depois acesse `http://localhost:8000`. `Ctrl+C` no terminal para parar.

Se preferir e usa VS Code, a extensão **Live Server** faz a mesma coisa com
um clique direito em `index.html` → "Open with Live Server".

---

## 2. Customização

### 2.1. Cores

Bloco `:root` no topo de `css/style.css`. As ilustrações em `images/*.svg`
têm as cores dentro do próprio arquivo e não acompanham essas variáveis.

**Ao mudar o CSS ou o JS, troque o código `?v=` no `index.html`** (na linha
do `style.css` e na do `main.js`). Sem isso, quem já visitou o site recebe a
página nova com o arquivo antigo guardado no navegador, e o layout quebra.

### 2.2. Fontes

**Archivo** em todo o texto, servida da pasta `fonts/`, sem chamada ao
Google. A Montserrat ficou só no nome ao lado da logo: `montserrat-logo.woff2`
contém apenas as letras de "DOC International Business". Para trocar, substitua
os `.woff2` e ajuste os `@font-face` no topo do CSS.

### 2.3. Textos e dados de contato

Abra `index.html` e procure por `TROCAR` (Ctrl+F) — os poucos pontos que
ainda dependem de uma decisão futura (link de rede social, endereço final
em produção) estão marcados com `<!-- TROCAR: ... -->`. O restante do
conteúdo (nome da empresa, serviços de importação/exportação, mercados de
atuação, dados de contato do diretor comercial) já está preenchido com as
informações reais fornecidas pela empresa:

- **WhatsApp / telefone**: `+55 (92) 98246-0567`. Aparece como
  `5592982460567` no `index.html` e na constante `WHATSAPP` do
  `js/main.js`. Se mudar, troque nos dois arquivos.
- **E-mail**: `dirley.cardoso@docworldbusiness.com`
- **Endereço**: Edifício Rio Madeira, Rua Costa Azevedo, 9 — Sala 901 —
  Centro, Manaus/AM
- **Responsável comercial**: Dirley Cardoso, Commercial Director

### 2.4. Mercados (seção `#mercados`)

Cada país aparece em três lugares, ligados pelo código ISO (`cn`, `us`...):

1. o botão `.pais` na lista (`data-artigo` é o nome com artigo, "a China",
   usado para montar as frases);
2. dois `<path data-pais="..">` no mapa: o território e a rota;
3. a `<option>` no formulário de contato.

Para remover um país, apague os três e atualize o "30 países".
A lista fica fechada em "Ver os 30 países"; o mapa funciona sem abri-la.

### 2.5. Serviços

Cada serviço é um `<li>` em `#servicos`. Se o total mudar, atualize também
o "18" do início da página.
São três colunas: importação, exportação e terceirização (`#outsourcing`).
À vista ficam só os quatro temas de cada uma: `ativarServicos()` esconde os
itens e mostra o botão "Ver todos os serviços". Sem JavaScript, tudo aparece.
Abaixo de 1000px, `ativarSanfona()` deixa só os três nomes, que abrem ao toque.

### 2.5.1. Telefone: a página como índice

Abaixo de 800px a página tem cerca de 4 telas. As seções com `data-dobra`
(como funciona, países e dúvidas) viram uma linha que abre ao toque; o texto
do atributo é o nome curto que aparece. Os transportes correm para o lado.
Tudo fica no bloco 13 do CSS e em `ativarSanfona()`. Sem JavaScript, as
seções aparecem abertas.

### 2.6. Formulário de contato

Não usa servidor e não guarda nada: monta a mensagem e abre o WhatsApp ou o
e-mail de quem está visitando. A lógica está em `ativarFormulario()`.

### 2.7. O que ainda falta para passar mais confiança

- **CNPJ** no rodapé.
- **Foto do Dirley** no bloco de contato.
- **LinkedIn oficial**. O ícone antigo levava para a página inicial do
  LinkedIn, por isso saiu.
- **Depoimentos ou casos de clientes**, com autorização.

### 2.8. SEO e Open Graph

No `<head>` do `index.html`, `<title>`/`meta description`/tags `og:*` já
estão preenchidas com o posicionamento real da empresa. Atualize
`og:url`, `og:image` e `<link rel="canonical">` para o domínio definitivo assim que o
site for publicado (ver seção 3).

---

## 3. Deploy gratuito

Qualquer uma das opções abaixo é gratuita e gera uma URL `https://`
funcionando em minutos, sem configuração de build.

### Opção A — Netlify (mais simples, arrastar e soltar)

1. Crie uma conta grátis em [app.netlify.com](https://app.netlify.com)
2. **Sites** → arraste a pasta inteira do projeto
   (`doc-international-business`) para a área indicada
3. Em segundos o Netlify gera uma URL tipo `nome-aleatorio.netlify.app`
4. (Opcional) **Site settings → Change site name** para um nome mais
   legível, ex: `docworldbusiness.netlify.app`

Via linha de comando:

```powershell
npm install -g netlify-cli
cd doc-international-business
netlify deploy --prod
```

### Opção B — Vercel

```powershell
npm install -g vercel
cd doc-international-business
vercel --prod
```

(Também dá para arrastar a pasta pelo painel web da Vercel, sem instalar
nada — procure "Deploy" na página inicial do painel.)

### Opção C — GitHub Pages

```powershell
cd doc-international-business
git init
git add .
git commit -m "Site institucional DOC International Business"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/doc-international-business.git
git push -u origin main
```

No GitHub: **Settings** → **Pages** → em "Source", selecione a branch
`main` e a pasta `/ (root)` → **Save**. Em 1-2 minutos o site fica em
`https://seu-usuario.github.io/doc-international-business/`.

---

## 4. Apontar um domínio próprio

Depois do deploy (seção 3) gerar uma URL tipo `algumacoisa.netlify.app`,
aponte o domínio definitivo (ex: `www.docworldbusiness.com`) para ele:

### 4.1. Comprar o domínio (se ainda não tiver)

- `.com`, `.com.br`: [registro.br](https://registro.br) (para `.com.br`),
  [namecheap.com](https://namecheap.com) ou [godaddy.com](https://godaddy.com)
  (para `.com` e outros) — Netlify/Vercel também vendem domínio direto no
  painel deles.

### 4.2. Netlify

**Domain settings → Add a domain** → digite o domínio → o Netlify mostra
os registros de DNS (registro **A** para o IP dele, ou trocar os
**nameservers**) para cadastrar no painel onde o domínio foi comprado.
HTTPS é configurado automaticamente depois que o DNS propaga.

### 4.3. Vercel

Mesmo princípio: **Settings → Domains** → adicione o domínio → a Vercel
mostra o registro DNS (`A` ou `CNAME`) para cadastrar no registrador do
domínio. HTTPS também é automático.

### 4.4. Propagação de DNS

Pode levar de alguns minutos até 24-48h para propagar globalmente — normal,
não é erro de configuração. Acompanhe em
[dnschecker.org](https://dnschecker.org).

---

## 5. Checklist antes de publicar em produção

- [ ] Todos os `TROCAR` no `index.html` foram revisados (Ctrl+F por
      "TROCAR")
- [ ] CNPJ, foto e LinkedIn incluídos (ver seção 2.7)
- [ ] Número de WhatsApp testado no início, no formulário, no rodapé e no
      botão flutuante
- [ ] Link "Abrir no Google Maps" cai no endereço certo
- [ ] `og:url` e `<link rel="canonical">` apontando para o domínio final,
      não mais o placeholder
- [ ] Testado o preview de compartilhamento colando o link publicado numa
      conversa do WhatsApp/LinkedIn
- [ ] Testado em pelo menos um celular de verdade (não só redimensionando
      a janela do navegador)
- [ ] Site publicado e, se aplicável, domínio próprio já apontando com
      HTTPS ativo

---

## 6. Créditos

Desenvolvido por [DCodes](https://www.dcodes.com.br/) para a DOC
International Business Ltda.
