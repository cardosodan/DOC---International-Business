/* ==========================================================================
   DOC INTERNATIONAL BUSINESS: JAVASCRIPT
   ==========================================================================
   JS puro, sem dependências. Cada função cuida de uma coisa só. Se o
   JavaScript não carregar, todo o conteúdo continua visível.
   ========================================================================== */

const WHATSAPP = "https://wa.me/5592982460567";
const EMAIL = "dirley.cardoso@docworldbusiness.com";

document.addEventListener("DOMContentLoaded", () => {
  [
    ativarMenuMobile,
    ativarCabecalho,
    ativarLinkAtivo,
    ativarFormulario,
    ativarMapa,
    ativarServicos,
    ativarSanfona,
    ativarBotaoFlutuante,
    atualizarAno,
  ].forEach((funcao) => {
    try {
      funcao();
    } catch (erro) {
      console.error(erro);
    }
  });
});

/* 1. Menu do celular ------------------------------------------------------ */
function ativarMenuMobile() {
  const botao = document.getElementById("botaoMenuMobile");
  const navegacao = document.getElementById("navegacao");

  const definir = (aberto) => {
    navegacao.classList.toggle("navegacao--aberta", aberto);
    botao.setAttribute("aria-expanded", String(aberto));
    botao.setAttribute("aria-label", aberto ? "Fechar menu" : "Abrir menu");
    document.body.style.overflow = aberto ? "hidden" : "";
  };

  botao.addEventListener("click", () => definir(botao.getAttribute("aria-expanded") !== "true"));
  navegacao.addEventListener("click", (evento) => {
    if (evento.target.closest("a")) definir(false);
  });
  document.addEventListener("keydown", (evento) => {
    if (evento.key === "Escape" && botao.getAttribute("aria-expanded") === "true") {
      definir(false);
      botao.focus();
    }
  });
  // Se a janela crescer com o menu aberto, a página não pode ficar travada
  window.matchMedia("(min-width: 900px)").addEventListener("change", () => definir(false));
}

/* 2. Linha embaixo do cabeçalho ao rolar ---------------------------------- */
function ativarCabecalho() {
  const cabecalho = document.getElementById("cabecalho");
  const verificar = () => cabecalho.classList.toggle("cabecalho--rolado", window.scrollY > 8);
  verificar();
  window.addEventListener("scroll", verificar, { passive: true });
}

/* 3. Marca no menu a seção que está na tela ------------------------------- */
function ativarLinkAtivo() {
  const links = new Map();
  document.querySelectorAll(".navegacao li a").forEach((link) => links.set(link.hash.slice(1), link));

  const observador = new IntersectionObserver(
    (entradas) => {
      entradas.forEach((entrada) => {
        const link = links.get(entrada.target.id);
        if (!link) return;
        if (entrada.isIntersecting) link.setAttribute("aria-current", "true");
        else link.removeAttribute("aria-current");
      });
    },
    { rootMargin: "-45% 0px -54% 0px" }
  );
  document.querySelectorAll("main section[id]").forEach((secao) => observador.observe(secao));
}

/* 4. Formulário: monta a mensagem e abre o WhatsApp ou o e-mail ------------
   Nada é enviado para servidor nenhum. */
function ativarFormulario() {
  const formulario = document.getElementById("formulario");
  const previa = document.getElementById("previa");
  const linkEmail = document.getElementById("linkEmail");
  const rotuloPais = document.getElementById("rotuloPais");

  const frases = {
    importar: { verbo: "quero importar", ligacao: "de", rotulo: "País de origem" },
    exportar: { verbo: "quero exportar", ligacao: "para", rotulo: "País de destino" },
    terceirizar: { verbo: "quero terceirizar meu comércio exterior", ligacao: "e opero com", rotulo: "País com que opera" },
  };

  // "de" + "a China" = "da China"; "para" + "a China" continua igual
  const unir = (ligacao, artigo) => {
    if (ligacao !== "de") return `${ligacao} ${artigo}`;
    const partes = artigo.match(/^(os|as|o|a) (.+)$/);
    return partes ? `d${partes[1]} ${partes[2]}` : `de ${artigo}`;
  };

  const montarMensagem = () => {
    const dados = new FormData(formulario);
    const frase = frases[dados.get("operacao")];
    const produto = dados.get("produto").trim();
    const nome = dados.get("nome").trim();
    const pais = dados.get("pais");

    let texto = `Olá! Vim pelo site da DOC e ${frase.verbo}`;
    if (produto) texto += dados.get("operacao") === "terceirizar" ? ` (${produto})` : ` ${produto}`;
    if (pais === "outro") texto += ` ${frase.ligacao} um país que não está na lista`;
    else if (pais) {
      const artigo = document.querySelector(`.pais[data-pais="${pais}"]`).dataset.artigo;
      texto += ` ${unir(frase.ligacao, artigo)}`;
    }
    texto += ".";
    if (nome) texto += ` Meu nome e empresa: ${nome}.`;
    return texto;
  };

  const atualizar = () => {
    const mensagem = montarMensagem();
    previa.textContent = mensagem;
    rotuloPais.textContent = frases[formulario.elements.operacao.value].rotulo;
    linkEmail.href = `mailto:${EMAIL}?subject=${encodeURIComponent("Contato pelo site da DOC")}&body=${encodeURIComponent(mensagem)}`;
  };

  formulario.addEventListener("input", atualizar);
  formulario.addEventListener("submit", (evento) => {
    evento.preventDefault();
    window.open(`${WHATSAPP}?text=${encodeURIComponent(montarMensagem())}`, "_blank", "noopener");
  });

  // Botões "Quero importar", "Quero exportar", "Quero terceirizar"
  document.querySelectorAll("[data-operacao]").forEach((link) => {
    link.addEventListener("click", () => {
      formulario.elements.operacao.value = link.dataset.operacao;
      atualizar();
    });
  });

  // Ao voltar de outra página o navegador pode restaurar campos preenchidos
  window.addEventListener("pageshow", atualizar);
  atualizar();
}

/* 5. Mapa: escolher um país destaca a rota e já preenche o formulário ------ */
function ativarMapa() {
  const mapa = document.querySelector(".mapa svg");
  const destino = document.getElementById("mapaDestino");
  const rotaTexto = document.getElementById("rotaTexto");
  const rotaLink = document.getElementById("rotaLink");
  const seletor = document.getElementById("pais");
  const botoes = document.querySelectorAll(".pais");

  const escolher = (codigo) => {
    mapa.querySelectorAll(".ativo").forEach((el) => el.classList.remove("ativo"));
    mapa.querySelectorAll(`[data-pais="${codigo}"]`).forEach((el) => el.classList.add("ativo"));

    const rota = mapa.querySelector(`.mapa__rotas [data-pais="${codigo}"]`);
    const fim = rota.getPointAtLength(rota.getTotalLength());
    destino.setAttribute("cx", fim.x);
    destino.setAttribute("cy", fim.y);
    destino.classList.add("ativo");

    botoes.forEach((botao) => {
      const ativo = botao.dataset.pais === codigo;
      botao.setAttribute("aria-pressed", String(ativo));
      if (!ativo) return;
      rotaTexto.textContent = `De Manaus para ${botao.dataset.artigo}`;
      rotaLink.firstChild.textContent = `Perguntar sobre ${botao.dataset.artigo} `;
    });

    seletor.value = codigo;
    seletor.dispatchEvent(new Event("input", { bubbles: true }));
  };

  botoes.forEach((botao) => botao.addEventListener("click", () => escolher(botao.dataset.pais)));
  mapa.querySelectorAll(".mapa__paises path").forEach((pais) => {
    pais.addEventListener("click", () => escolher(pais.dataset.pais));
  });
}

/* 6. Serviços: mostra só os temas e abre os itens no botão ----------------- */
function ativarServicos() {
  document.querySelectorAll(".servicos__mais").forEach((botao) => {
    const lista = document.getElementById(botao.getAttribute("aria-controls"));
    const definir = (aberto) => {
      lista.classList.toggle("servicos__grupos--fechado", !aberto);
      botao.setAttribute("aria-expanded", String(aberto));
      botao.textContent = aberto ? "Ver menos" : "Ver todos os serviços";
    };
    definir(false);
    botao.hidden = false;
    botao.addEventListener("click", () => definir(botao.getAttribute("aria-expanded") !== "true"));
  });
}

/* 7. Serviços no celular: só os três nomes, que abrem ao toque ------------- */
function ativarSanfona() {
  const celular = window.matchMedia("(max-width: 999px)");

  const montar = () => {
    document.querySelectorAll(".servicos__lado").forEach((lado) => {
      const titulo = lado.querySelector("h3");
      const corpo = lado.querySelector(".servicos__corpo");
      const nome = titulo.textContent;
      lado.classList.toggle("servicos__lado--sanfona", celular.matches);

      if (!celular.matches) {
        titulo.textContent = nome;
        corpo.hidden = false;
        return;
      }
      const botao = document.createElement("button");
      botao.type = "button";
      botao.className = "servicos__abrir";
      botao.textContent = nome;
      botao.setAttribute("aria-controls", corpo.id);
      const definir = (aberto) => {
        corpo.hidden = !aberto;
        botao.setAttribute("aria-expanded", String(aberto));
      };
      botao.addEventListener("click", () => definir(corpo.hidden));
      titulo.replaceChildren(botao);
      // quem chega por um link direto (ex.: #outsourcing) já encontra aberto
      definir(lado.id !== "" && location.hash === `#${lado.id}`);
    });
  };

  montar();
  celular.addEventListener("change", montar);
}

/* 8. Botão flutuante: some no início e no contato, onde já há botão -------- */
function ativarBotaoFlutuante() {
  const botao = document.querySelector(".whatsapp-flutuante");
  const visiveis = new Set();
  const observador = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => (e.isIntersecting ? visiveis.add(e.target) : visiveis.delete(e.target)));
    botao.classList.toggle("whatsapp-flutuante--visivel", visiveis.size === 0);
  });
  document.querySelectorAll("#inicio, #contato, .rodape").forEach((el) => observador.observe(el));
}

/* 9. Ano do rodapé -------------------------------------------------------- */
function atualizarAno() {
  document.getElementById("anoAtual").textContent = new Date().getFullYear();
}
