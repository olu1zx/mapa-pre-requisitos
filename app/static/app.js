const notice = document.querySelector("#notice");
let currentGraph = { vertices: [], arestas: [], lista_adjacencia: {} };
let noticeTimer;

async function api(path, options = {}) {
  const response = await fetch(path, {
    ...options,
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.erro || "Não foi possível concluir a operação.");
  return data;
}

function showNotice(message, isError = false) {
  notice.textContent = message;
  notice.hidden = false;
  notice.classList.toggle("is-error", isError);
  clearTimeout(noticeTimer);
  noticeTimer = setTimeout(() => { notice.hidden = true; }, 4200);
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, (character) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;",
  })[character]);
}

function renderOptions() {
  const selects = [
    [document.querySelector("#edge-course"), "Disciplina que exige"],
    [document.querySelector("#edge-prerequisite"), "Pré-requisito necessário"],
    [document.querySelector("#bfs-start"), "Selecione uma disciplina"],
  ];
  for (const [select, placeholder] of selects) {
    const previous = select.value;
    select.replaceChildren(new Option(placeholder, ""));
    for (const name of currentGraph.vertices) select.add(new Option(name, name));
    if (currentGraph.vertices.includes(previous)) select.value = previous;
  }
}

function renderStats(analysis) {
  document.querySelector("#stat-vertices").textContent = currentGraph.vertices.length;
  document.querySelector("#stat-edges").textContent = currentGraph.arestas.length;
  const health = document.querySelector("#stat-health");
  const note = document.querySelector("#stat-health-note");
  const indicator = document.querySelector("#health-indicator");
  if (analysis.tem_ciclo) {
    health.textContent = "Ciclo encontrado";
    note.textContent = "revise as dependências";
    indicator.classList.add("is-error");
  } else {
    health.textContent = "Sem ciclos";
    note.textContent = "sequência possível";
    indicator.classList.remove("is-error");
  }
}

function renderGraph() {
  const container = document.querySelector("#graph-view");
  if (!currentGraph.vertices.length) {
    container.innerHTML = '<div class="empty-state">Nenhuma disciplina cadastrada. Adicione a primeira no painel “Editar o mapa”.</div>';
    return;
  }

  container.innerHTML = currentGraph.vertices.map((name) => {
    const prerequisites = currentGraph.lista_adjacencia[name] || [];
    const chips = prerequisites.length
      ? prerequisites.map((prerequisite) => `<span class="prereq-chip">${escapeHtml(prerequisite)} <button type="button" data-remove-edge="${escapeHtml(name)}" data-prerequisite="${escapeHtml(prerequisite)}" aria-label="Remover pré-requisito ${escapeHtml(prerequisite)} de ${escapeHtml(name)}">×</button></span>`).join("")
      : '<span class="no-prereq">Sem pré-requisitos</span>';
    return `<article class="course-card"><div class="course-card-top"><div class="course-name"><i class="course-node"></i>${escapeHtml(name)}</div><button type="button" class="remove-course" data-remove-vertex="${escapeHtml(name)}" aria-label="Remover ${escapeHtml(name)}" title="Remover disciplina">×</button></div><p class="prereq-label">PRECISA CURSAR ANTES</p><div class="prereq-list">${chips}</div></article>`;
  }).join("");
}

function renderBfs(data) {
  const box = document.querySelector("#bfs-result");
  const total = data.niveis.reduce((sum, level) => sum + level.length, 0) - 1;
  const levels = data.niveis.map((level, index) => {
    const items = level.map((name) => `<span class="level-item">${escapeHtml(name)} <small>N${index}</small></span>`).join("");
    return `<div class="level-list">${items}</div>`;
  }).join("");
  const note = total === 0 ? "Nenhum pré-requisito cadastrado para esta disciplina." : `${total} disciplina(s) alcançável(is) a partir do ponto inicial.`;
  box.classList.remove("empty-result");
  box.innerHTML = `<div class="result-title"><span class="result-mark">↳</span> Níveis a partir de ${escapeHtml(data.inicio)} <span>· ${note}</span></div>${levels}`;
}

function renderAnalysis(data) {
  const container = document.querySelector("#analysis-result");
  if (data.tem_ciclo) {
    const cycle = data.ciclo.map(escapeHtml).join(" <b>→</b> ");
    container.innerHTML = `<div class="analysis-status is-error">Ciclo detectado: a sequência precisa de revisão.</div><div class="cycle-path">${cycle}</div>`;
    return;
  }
  const order = data.ordem_sugerida.map((name, index) => `<span>${index + 1}. ${escapeHtml(name)}</span>`).join("");
  container.innerHTML = `<div class="analysis-status">Nenhum ciclo encontrado · ordem sugerida (pré-requisitos primeiro)</div><div class="order-list">${order || "<span>Cadastre disciplinas para montar uma ordem.</span>"}</div>`;
}

async function refreshGraph() {
  const [graph, analysis] = await Promise.all([api("/api/grafo"), api("/api/analise")]);
  currentGraph = graph;
  renderOptions();
  renderStats(analysis);
  renderGraph();
  renderAnalysis(analysis);
}

document.querySelector("#vertex-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const input = document.querySelector("#vertex-name");
  try {
    const result = await api("/api/vertices", { method: "POST", body: JSON.stringify({ nome: input.value }) });
    input.value = "";
    await refreshGraph();
    showNotice(result.mensagem);
  } catch (error) { showNotice(error.message, true); }
});

document.querySelector("#edge-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const disciplina = document.querySelector("#edge-course").value;
  const pre_requisito = document.querySelector("#edge-prerequisite").value;
  try {
    const result = await api("/api/arestas", { method: "POST", body: JSON.stringify({ disciplina, pre_requisito }) });
    await refreshGraph();
    showNotice(result.mensagem);
  } catch (error) { showNotice(error.message, true); }
});

document.querySelector("#bfs-form").addEventListener("submit", async (event) => {
  event.preventDefault();
  const start = document.querySelector("#bfs-start").value;
  try {
    renderBfs(await api(`/api/bfs?inicio=${encodeURIComponent(start)}`));
  } catch (error) { showNotice(error.message, true); }
});

document.querySelector("#analyze-button").addEventListener("click", async () => {
  try {
    const data = await api("/api/analise");
    renderAnalysis(data);
    renderStats(data);
  } catch (error) { showNotice(error.message, true); }
});

document.querySelector("#graph-view").addEventListener("click", async (event) => {
  const vertexButton = event.target.closest("[data-remove-vertex]");
  const edgeButton = event.target.closest("[data-remove-edge]");
  try {
    if (vertexButton) {
      const nome = vertexButton.dataset.removeVertex;
      const result = await api("/api/vertices", { method: "DELETE", body: JSON.stringify({ nome }) });
      await refreshGraph();
      showNotice(result.mensagem);
    } else if (edgeButton) {
      const disciplina = edgeButton.dataset.removeEdge;
      const pre_requisito = edgeButton.dataset.prerequisite;
      const result = await api("/api/arestas", { method: "DELETE", body: JSON.stringify({ disciplina, pre_requisito }) });
      await refreshGraph();
      showNotice(result.mensagem);
    }
  } catch (error) { showNotice(error.message, true); }
});

refreshGraph().catch((error) => {
  document.querySelector("#graph-view").innerHTML = '<div class="empty-state">Não foi possível carregar o grafo. Reinicie o servidor e tente novamente.</div>';
  showNotice(error.message, true);
});
