"use strict";

const scorecardUrl = new URL("../SCOREBOARD.md", document.baseURI);
const coverage = document.querySelector("#coverage");
const refresh = document.querySelector("#refresh");
const notice = document.querySelector("#notice");
const dateFormat = new Intl.DateTimeFormat("en-GB", {
  timeZone: "Europe/Madrid",
  hour: "2-digit",
  minute: "2-digit",
  second: "2-digit",
});

let results = [];
let currentMarkdown;

function section(markdown, heading) {
  const lines = markdown.split(/\r?\n/);
  const start = lines.findIndex((line) => line.trim() === `## ${heading}`);
  if (start < 0) throw new Error(`Missing the “${heading}” section.`);
  const end = lines.findIndex((line, index) => index > start && /^##\s/.test(line));
  return lines.slice(start + 1, end < 0 ? lines.length : end).join("\n");
}

function tableRows(markdown, columns) {
  const lines = markdown.split("\n");
  const start = lines.findIndex((line) => line.trim().startsWith("|"));
  if (start < 0) return [];

  const body = lines.slice(start + 2);
  const end = body.findIndex((line) => !line.trim().startsWith("|"));
  const entries = end < 0 ? body : body.slice(0, end);
  return entries
    .map((line) => line.trim().slice(1, -1).split(/(?<!\\)\|/).map((cell) => cell.trim().replace(/\\\|/g, "|")))
    .filter((row) => row.length === columns);
}

function markdownLink(value) {
  return value.match(/\[([^\]]+)\]\(([^)]+)\)/);
}

function plain(value) {
  return value.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1").replace(/\*\*|__|`/g, "");
}

function amount(value) {
  const match = plain(value).replace(/,/g, "").replace(/−/g, "-").match(/([+\-]?)\s*€?\s*(\d+(?:\.\d+)?)/);
  return match ? Number(match[1] + match[2]) : null;
}

function element(tag, value = "", className = "") {
  const node = document.createElement(tag);
  node.textContent = value;
  node.className = className;
  return node;
}

function setText(id, value) {
  document.getElementById(id).textContent = value;
}

function evidence(value) {
  const link = markdownLink(value);
  const cell = element("td", plain(value));
  if (!link) return cell;

  try {
    const url = new URL(link[2], scorecardUrl);
    if (url.protocol === "http:" || url.protocol === "https:") {
      const anchor = element("a", link[1]);
      anchor.href = url.href;
      cell.replaceChildren(anchor);
    }
  } catch {
    // A malformed evidence URL can still be shown as a label.
  }
  return cell;
}

function versionId(value) {
  return value.toLowerCase().match(/\bv\d+\b/)?.[0] ?? value.toLowerCase();
}

function decisionClass(decision) {
  if (/discard|reject|roll(?:ed)?[ -]?back/i.test(decision)) return "discarded";
  if (/incomplete|pending/i.test(decision)) return "incomplete";
  if (/live|deployed/i.test(decision)) return "live";
  return "";
}

function deltaCell(value) {
  const delta = amount(value);
  const direction = delta > 0 ? "gain" : delta < 0 ? "loss" : "";
  return element("td", plain(value), `number ${direction}`);
}

function renderDeployment(deployment) {
  const version = deployment.match(/\*\*([^*]+)\*\*/)?.[1] ?? "Unspecified";
  const commit = deployment.match(/`([\da-f-]{7,})`/i)?.[1] ?? "";
  const liveResults = results.filter((row) => versionId(row.version) === versionId(version) && row.amount !== null);
  const liveResult = liveResults.find((row) => /\b20\b.*public/i.test(row.coverage)) ?? liveResults[0];

  setText("live-version", version);
  setText("live-commit", commit);
  setText("live-estimate", liveResult ? plain(liveResult.estimate) : "—");
  setText("live-coverage", liveResult?.coverage ?? "Estimate pending");
}

function renderChart(rows) {
  const chart = document.getElementById("chart");
  const ranked = rows.filter((row) => row.amount !== null).sort((a, b) => b.amount - a.amount);
  if (!ranked.length) {
    chart.replaceChildren(element("div", "Estimated sales are pending for this set.", "empty"));
    return;
  }

  const min = Math.min(0, ...ranked.map((row) => row.amount));
  const max = Math.max(1, ...ranked.map((row) => row.amount));
  const scale = (value) => ((value - min) / (max - min)) * 100;
  const origin = scale(0);

  chart.replaceChildren(...ranked.map((row) => {
    const line = element("div", "", "bar-row");
    const name = element("div", "", "bar-version");
    name.append(element("span", row.version), element("small", row.decision, "bar-decision"));
    const track = element("div", "", "bar-track");
    track.setAttribute("aria-hidden", "true");

    const fill = element("div", "", `bar-fill ${decisionClass(row.decision)}`);
    const marker = element("div", "", "bar-marker");
    const end = scale(row.amount);
    fill.style.left = `${Math.min(origin, end)}%`;
    fill.style.width = `${Math.abs(end - origin)}%`;
    marker.style.left = `${origin}%`;
    track.append(fill, marker);
    line.append(name, track, element("span", plain(row.estimate), "bar-amount"));
    return line;
  }));
}

function renderResults() {
  const visible = results.filter((row) => row.coverage === coverage.value);
  renderChart(visible);

  const body = document.getElementById("attempts");
  if (!visible.length) {
    const line = element("tr");
    const cell = element("td", "No experiment results recorded yet.", "empty");
    cell.colSpan = 7;
    line.append(cell);
    body.replaceChildren(line);
    return;
  }

  body.replaceChildren(...visible.map((row) => {
    const line = element("tr");
    const version = element("th", row.version);
    version.scope = "row";
    line.append(
      version,
      element("td", row.decision, `decision ${decisionClass(row.decision)}`),
      element("td", row.coverage),
      element("td", plain(row.estimate), "number"),
      deltaCell(row.reference),
      deltaCell(row.uplift),
      evidence(row.evidence),
    );
    return line;
  }));
}

function renderPublic(observations) {
  const observed = observations.filter(([, rank, eur]) => amount(rank) !== null || amount(eur) !== null);
  const latest = observed.at(-1);
  setText("public-rank", latest ? plain(latest[1]) : "—");
  setText("public-summary", latest ? `${plain(latest[2])} · ${plain(latest[0])}` : "Awaiting a recorded observation");
  document.getElementById("public-table").hidden = !latest;
  document.getElementById("public-empty").hidden = Boolean(latest);

  document.getElementById("observations").replaceChildren(...observed.slice().reverse().map(([date, rank, eur, commit, source]) => {
    const line = element("tr");
    const observedAt = element("th", plain(date));
    observedAt.scope = "row";
    line.append(observedAt, element("td", plain(rank), "number"), element("td", plain(eur), "number"), element("td", plain(commit)), evidence(source));
    return line;
  }));
}

function render(markdown) {
  // Read each section before updating the page, so a partial edit keeps the previous view.
  const deployment = section(markdown, "Development deployment");
  const observations = tableRows(section(markdown, "Public leaderboard observations"), 5);
  results = tableRows(section(markdown, "Internal results"), 7)
    .map(([version, decision, testCoverage, estimate, reference, uplift, source]) => ({
      version: plain(version),
      decision: plain(decision),
      coverage: plain(testCoverage) || "Coverage unspecified",
      amount: amount(estimate),
      estimate,
      reference,
      uplift,
      evidence: source,
    }));

  const previous = coverage.value;
  const scopes = [...new Set(results.map((row) => row.coverage))];
  coverage.replaceChildren(...scopes.map((scope) => new Option(scope, scope)));
  if (scopes.includes(previous)) coverage.value = previous;
  document.getElementById("filter").hidden = scopes.length <= 1;

  renderDeployment(deployment);
  renderResults();
  renderPublic(observations);
}

async function loadScorecard() {
  if (refresh.disabled) return;
  refresh.disabled = true;

  try {
    const response = await fetch(scorecardUrl, { cache: "no-store" });
    if (!response.ok) throw new Error(`The scorecard returned HTTP ${response.status}.`);
    const markdown = await response.text();
    if (markdown !== currentMarkdown) {
      render(markdown);
      currentMarkdown = markdown;
    }
    notice.hidden = true;
    setText("refresh-time", `Scorecard read at ${dateFormat.format(new Date())} Madrid`);
  } catch (error) {
    notice.hidden = false;
    notice.textContent = location.protocol === "file:"
      ? "Serve the repository over localhost so this page can read SCOREBOARD.md."
      : `Couldn’t read SCOREBOARD.md. ${error.message}`;
    setText("refresh-time", currentMarkdown ? "Showing the last loaded scorecard" : "Scorecard unavailable");
  } finally {
    refresh.disabled = false;
  }
}

coverage.addEventListener("change", renderResults);
refresh.addEventListener("click", loadScorecard);
loadScorecard();
setInterval(() => {
  if (!document.hidden) loadScorecard();
}, 30_000);
