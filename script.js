const DEMO_JOB_SETS = {
  "Junior Accountant": {
    industry: "Finance",
    must_have: [
      "Accounting degree or AAT Level 3",
      "Excel",
      "Bank reconciliation",
      "Journal entries",
      "Attention to detail",
    ],
    nice_to_have: ["Power BI", "Xero", "QuickBooks", "VAT returns", "Month-end reporting"],
  },
  "Junior Marketing Analyst": {
    industry: "Marketing",
    must_have: ["Google Analytics", "Excel", "Campaign reporting", "Data visualisation", "Clear communication"],
    nice_to_have: ["Power BI", "SQL", "A/B testing", "SEO", "Social media analytics"],
  },
  "Junior Operations Coordinator": {
    industry: "Operations",
    must_have: ["Process documentation", "Excel", "Stakeholder coordination", "Scheduling", "Problem solving"],
    nice_to_have: [
      "Power Automate",
      "Inventory tracking",
      "Tableau",
      "Lean process improvement",
      "Customer support operations",
    ],
  },
};

const DEMO_CVS = [
  {
    name: "Maya Patel",
    target: "Junior Accountant",
    tag: "Exact match",
    text:
      "Maya Patel\nJunior Accountant\n\nAccounting graduate with AAT Level 3, strong Excel skills, bank reconciliation experience, journal entries, VAT returns, month-end reporting, Xero, QuickBooks, and Power BI dashboards. Known for attention to detail and accurate finance documentation.",
  },
  {
    name: "Oliver Chen",
    target: "Junior Marketing Analyst",
    tag: "Exact match",
    text:
      "Oliver Chen\nJunior Marketing Analyst\n\nMarketing analytics graduate with Google Analytics, Excel, campaign reporting, data visualisation, clear communication, SQL, Power BI, A/B testing, SEO, and social media analytics experience from internship projects.",
  },
  {
    name: "Aisha Green",
    target: "Junior Operations Coordinator",
    tag: "Exact match",
    text:
      "Aisha Green\nJunior Operations Coordinator\n\nOperations assistant with process documentation, Excel trackers, stakeholder coordination, scheduling, problem solving, inventory tracking, Power Automate, Tableau, lean process improvement, and customer support operations experience.",
  },
  {
    name: "Sam Rivera",
    target: "Cross-industry",
    tag: "Transferable",
    text:
      "Sam Rivera\nCommunity Projects Coordinator\n\nLed a volunteer food-bank scheduling project for 40 volunteers, built no-code dashboards, automated weekly status updates, documented processes, solved logistics issues, coordinated stakeholders, and delivered an excellent final project using Power Automate, Excel, and Tableau. Does not have a formal accounting licence or Google Analytics experience.",
  },
  {
    name: "Ben Walker",
    target: "Junior Accountant",
    tag: "Near match",
    text:
      "Ben Walker\nFinance Assistant\n\nExperience with Excel, invoice checking, bank reconciliation, QuickBooks, VAT return support, and careful record keeping. Some exposure to journal entries, but no AAT qualification listed.",
  },
  {
    name: "Nina Brooks",
    target: "Junior Marketing Analyst",
    tag: "Near match",
    text:
      "Nina Brooks\nMarketing Assistant\n\nCreated campaign reporting packs, used Excel and Google Analytics, wrote clear stakeholder updates, supported SEO checks, and reviewed social media analytics. Limited SQL experience.",
  },
  {
    name: "Leo Martin",
    target: "Junior Operations Coordinator",
    tag: "Near match",
    text:
      "Leo Martin\nCustomer Operations Assistant\n\nManaged scheduling, customer support operations, stakeholder coordination, problem solving, Excel trackers, and process documentation for a student support desk. No Power Automate listed.",
  },
  {
    name: "Priya Shah",
    target: "Junior Accountant",
    tag: "Partial match",
    text:
      "Priya Shah\nData Assistant\n\nStrong Excel, Power BI, data visualisation, SQL, and reporting experience. Supported budget tracking but has no accounting degree, AAT licence, bank reconciliation, or journal entries.",
  },
  {
    name: "Tom Evans",
    target: "Junior Marketing Analyst",
    tag: "Partial match",
    text:
      "Tom Evans\nContent Coordinator\n\nClear communication, SEO, social media analytics, campaign reporting, and A/B testing exposure. Basic Excel. No Google Analytics or SQL evidence found.",
  },
  {
    name: "Hannah Lewis",
    target: "Junior Operations Coordinator",
    tag: "Partial match",
    text:
      "Hannah Lewis\nAdmin Assistant\n\nScheduling, stakeholder coordination, customer support, and careful documentation. Limited Excel and no clear process improvement, automation, inventory tracking, or dashboard evidence.",
  },
];

const aliases = {
  "accounting degree or aat level 3": ["accounting graduate", "accounting degree", "aat level 3"],
  "clear communication": ["clear communication", "stakeholder updates", "communication"],
  "data visualisation": ["data visualisation", "dashboards", "dashboard"],
  "stakeholder coordination": ["stakeholder coordination", "coordinated stakeholders"],
  "process documentation": ["process documentation", "documented processes", "documentation"],
  "lean process improvement": ["lean process improvement", "process improvement"],
  "month-end reporting": ["month-end reporting", "month end reporting"],
};

let currentAnalysis = null;
let savedResults = [];

const roleSelect = document.querySelector("#role-template");
const candidateSelect = document.querySelector("#candidate-select");
const mustHaveInput = document.querySelector("#must-have");
const niceToHaveInput = document.querySelector("#nice-to-have");
const candidatePanel = document.querySelector("#candidate-panel");
const resultsPanel = document.querySelector("#results");
const saveNotice = document.querySelector("#save-notice");

function normalise(text) {
  return text.toLowerCase().replace(/[^a-z0-9+/#. ]+/g, " ");
}

function splitRequirements(rawText) {
  return rawText
    .split("\n")
    .map((line) => line.replace(/^[-\s]+/, "").trim())
    .filter(Boolean);
}

function matched(requirement, cvText) {
  const requirementNorm = normalise(requirement);
  const cvNorm = normalise(cvText);
  const phrases = aliases[requirementNorm] || [requirementNorm];
  return phrases.some((phrase) => cvNorm.includes(phrase));
}

function evidence(requirement, cvText) {
  const sentences = cvText.split(/(?<=[.!?])\s+|\n+/);
  const found = sentences.find((sentence) => matched(requirement, sentence));
  return found ? found.trim() : "No clear evidence found";
}

function strengthBonus(cvText) {
  const cvNorm = normalise(cvText);
  const signals = {
    "excellent projects": ["excellent final project", "project"],
    volunteering: ["volunteer", "food-bank"],
    automation: ["automated", "automation", "power automate"],
    "leadership or coordination": ["led", "coordinated", "managed"],
    "dashboard building": ["dashboard", "tableau", "power bi"],
  };
  const found = Object.entries(signals)
    .filter(([, terms]) => terms.some((term) => cvNorm.includes(term)))
    .map(([label]) => label);
  return { bonus: Math.min(found.length * 4, 20), found };
}

function scoreCv(candidateName, cvText, roleName, mustHave, niceToHave) {
  const mustHits = mustHave.filter((item) => matched(item, cvText));
  const niceHits = niceToHave.filter((item) => matched(item, cvText));
  const mustRatio = mustHits.length / Math.max(mustHave.length, 1);
  const niceRatio = niceHits.length / Math.max(niceToHave.length, 1);
  const { bonus, found } = strengthBonus(cvText);
  let score = Math.round(mustRatio * 70 + niceRatio * 15 + Math.min(bonus, 6));

  if (mustRatio < 0.4) score = Math.min(score, 45);
  else if (mustRatio < 0.6) score = Math.min(score, 58);
  else if (mustRatio < 0.8) score = Math.min(score, 68);
  else if (mustRatio === 1 && niceRatio >= 0.8) score = Math.max(score, 92);

  const requirements = [];
  const breakdownScores = {};

  mustHave.forEach((item) => {
    const isMatched = mustHits.includes(item);
    breakdownScores[item] = isMatched ? 3 : 0;
    requirements.push({
      requirement: item,
      importance: "must-have",
      cv_evidence: evidence(item, cvText),
      score: isMatched ? 3 : 0,
      confidence: isMatched ? "high" : "medium",
      human_review_needed: !isMatched,
      comment: isMatched ? "Direct evidence found." : "Must-have evidence is missing or unclear.",
    });
  });

  niceToHave.forEach((item) => {
    const isMatched = niceHits.includes(item);
    breakdownScores[item] = isMatched ? 3 : 0;
    requirements.push({
      requirement: item,
      importance: "nice-to-have",
      cv_evidence: evidence(item, cvText),
      score: isMatched ? 3 : 0,
      confidence: isMatched ? "high" : "medium",
      human_review_needed: !isMatched,
      comment: isMatched ? "Nice-to-have evidence found." : "No clear nice-to-have evidence found.",
    });
  });

  const missingMust = mustHave.filter((item) => !mustHits.includes(item));
  const missingNice = niceToHave.filter((item) => !niceHits.includes(item));
  const riskFlags = [];
  if (missingMust.length) riskFlags.push(`Missing or unclear must-have evidence: ${missingMust.slice(0, 3).join(", ")}.`);
  if (mustRatio < 0.6) riskFlags.push("Normal mode caps candidates who miss several must-have requirements.");

  return {
    candidate_name: candidateName,
    role_name: roleName,
    scoring_mode: "normal",
    overall_match_score: Math.max(0, Math.min(score, 100)),
    candidate_summary: `${candidateName} matched ${mustHits.length} of ${mustHave.length} must-have requirements and ${niceHits.length} of ${niceToHave.length} nice-to-have requirements for ${roleName}. Scored using normal mode.`,
    requirements,
    breakdown_scores: breakdownScores,
    matched_skills: [...mustHits, ...niceHits],
    missing_or_weak_skills: [...missingMust, ...missingNice],
    risk_flags: riskFlags.length ? riskFlags : ["No major evidence gaps identified from the supplied CV text."],
    suggested_interview_questions: (missingMust.slice(0, 2).length ? missingMust.slice(0, 2) : mustHits.slice(0, 2)).map((item) => ({
      question: `Can you give a concrete example of your experience with ${item}?`,
      reason: "Validate depth and recency of evidence.",
    })),
    responsible_ai_notes: [
      "This tool supports human review and does not make hiring decisions.",
      "Scores are based only on the provided CV text and selected requirements.",
      "Protected characteristics must not be inferred or considered.",
      "Human review is required for missing, unclear, or transferable evidence.",
    ],
    darkhorse_signals: found,
  };
}

function requirementStatus(item) {
  if (item.score >= 3) return "matched";
  if (item.score > 0 || (item.cv_evidence && item.cv_evidence !== "No clear evidence found")) return "partial";
  return "missing";
}

function missingCriteriaCount(analysis) {
  return analysis.requirements.filter((item) => requirementStatus(item) === "missing").length;
}

function fitCategory(analysis) {
  if (analysis.overall_match_score >= 80 && missingCriteriaCount(analysis) === 0) return "Strong evidence";
  if (analysis.overall_match_score >= 55) return "Partial evidence";
  return "Needs review";
}

function strongestRequirement(analysis) {
  const matchedItem = analysis.requirements.find((item) => item.score >= 3);
  return matchedItem ? matchedItem.requirement : "None identified";
}

function weakestRequirement(analysis) {
  if (analysis.requirements.every((item) => requirementStatus(item) === "matched")) return "No weak requirement identified";
  return [...analysis.requirements].sort((a, b) => a.score - b.score)[0]?.requirement || "None identified";
}

function recruiterNextStep(analysis) {
  const category = fitCategory(analysis);
  if (category === "Strong evidence") return "Review evidence notes and prepare focused follow-up questions.";
  if (category === "Partial evidence") return "Verify weaker criteria before moving the review forward.";
  return "Clarify must-have evidence before giving this CV review priority.";
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function renderCandidatePanel() {
  const candidate = DEMO_CVS.find((item) => item.name === candidateSelect.value);
  candidatePanel.innerHTML = `
    <strong>${escapeHtml(candidate.name)}</strong><br>
    <span class="muted">Demo tag: ${escapeHtml(candidate.tag)} | Target role: ${escapeHtml(candidate.target)}</span>
  `;
}

function renderRoleCriteria() {
  const role = DEMO_JOB_SETS[roleSelect.value];
  mustHaveInput.value = role.must_have.join("\n");
  niceToHaveInput.value = role.nice_to_have.join("\n");
}

function populateSelects() {
  roleSelect.innerHTML = Object.keys(DEMO_JOB_SETS)
    .map((role) => `<option value="${escapeHtml(role)}">${escapeHtml(role)}</option>`)
    .join("");
  candidateSelect.innerHTML = DEMO_CVS.map((candidate) => `<option value="${escapeHtml(candidate.name)}">${escapeHtml(candidate.name)}</option>`).join("");
  renderRoleCriteria();
  renderCandidatePanel();
}

function renderList(targetId, items) {
  const target = document.querySelector(targetId);
  target.innerHTML = items.length
    ? items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")
    : '<li class="muted">None identified from the supplied CV text.</li>';
}

function renderAnalysis(analysis) {
  resultsPanel.classList.remove("hidden");
  saveNotice.classList.add("hidden");

  document.querySelector("#snapshot-grid").innerHTML = [
    ["Match score", `${analysis.overall_match_score}/100`, "score-card"],
    ["Fit category", fitCategory(analysis), ""],
    ["Strongest matched requirement", strongestRequirement(analysis), ""],
    ["Weakest requirement", weakestRequirement(analysis), ""],
    ["Missing criteria", String(missingCriteriaCount(analysis)), ""],
    ["Recruiter next step", recruiterNextStep(analysis), ""],
  ]
    .map(
      ([label, value, className]) =>
        `<article class="snapshot-card ${className}"><span>${escapeHtml(label)}</span><strong>${escapeHtml(value)}</strong></article>`,
    )
    .join("");

  document.querySelector("#evidence-table").innerHTML = analysis.requirements
    .map((item) => {
      const status = requirementStatus(item);
      return `
        <tr>
          <td>${escapeHtml(item.requirement)}</td>
          <td>${escapeHtml(item.importance)}</td>
          <td><span class="status-${status}">${status}</span></td>
          <td>${escapeHtml(item.cv_evidence)}</td>
          <td>${escapeHtml(item.confidence)}</td>
          <td><textarea aria-label="Recruiter note for ${escapeHtml(item.requirement)}"></textarea></td>
        </tr>
      `;
    })
    .join("");

  renderList("#missing-list", analysis.missing_or_weak_skills);
  renderList("#risk-list", analysis.risk_flags);

  document.querySelector("#question-list").innerHTML = analysis.suggested_interview_questions
    .map(
      (item) => `
        <article>
          <strong>${escapeHtml(item.question)}</strong>
          <p class="muted">${escapeHtml(item.reason)}</p>
        </article>
      `,
    )
    .join("");
}

function markdownReport(analysis) {
  const requirementRows = analysis.requirements
    .map(
      (item) =>
        `| ${item.requirement} | ${item.importance} | ${item.score} | ${item.confidence} | ${item.human_review_needed} | ${item.cv_evidence} | ${item.comment} |`,
    )
    .join("\n");
  return `# Recruiter AI Screening Report

Human review notice: This tool supports human review. It does not make hiring decisions.

## Overall Match Score

${analysis.overall_match_score}/100

## Candidate Summary

${analysis.candidate_summary}

## Requirements Evidence

| Requirement | Importance | Score | Confidence | Human Review Needed | CV Evidence | Comment |
| --- | --- | --- | --- | --- | --- | --- |
${requirementRows}

## Matched Skills

${analysis.matched_skills.map((item) => `- ${item}`).join("\n") || "- None identified."}

## Missing or Weak Skills

${analysis.missing_or_weak_skills.map((item) => `- ${item}`).join("\n") || "- None identified."}

## Risk Flags

${analysis.risk_flags.map((item) => `- ${item}`).join("\n")}

## Suggested Interview Questions

${analysis.suggested_interview_questions.map((item) => `- ${item.question} Reason: ${item.reason}`).join("\n")}
`;
}

function downloadFile(filename, mimeType, content) {
  const blob = new Blob([content], { type: mimeType });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}

function exportAnalysis(type) {
  if (!currentAnalysis) return;
  const base = currentAnalysis.candidate_name.toLowerCase().replaceAll(" ", "_");
  if (type === "json") {
    downloadFile(`${base}_analysis.json`, "application/json", JSON.stringify(currentAnalysis, null, 2));
  }
  if (type === "csv") {
    const rows = [["Requirement", "Type", "Status", "Evidence found in CV", "Confidence"]];
    currentAnalysis.requirements.forEach((item) => {
      rows.push([item.requirement, item.importance, requirementStatus(item), item.cv_evidence, item.confidence]);
    });
    const csv = rows.map((row) => row.map((cell) => `"${String(cell).replaceAll('"', '""')}"`).join(",")).join("\n");
    downloadFile(`${base}_requirements.csv`, "text/csv", csv);
  }
  if (type === "markdown") {
    downloadFile(`${base}_report.md`, "text/markdown", markdownReport(currentAnalysis));
  }
}

function renderSaved() {
  const target = document.querySelector("#saved-candidates");
  const controls = document.querySelector("#compare-controls");
  if (!savedResults.length) {
    target.innerHTML = '<p class="muted">Saved candidate reviews will appear here after screening.</p>';
    controls.classList.add("hidden");
    document.querySelector("#compare-table").innerHTML = "";
    return;
  }

  target.innerHTML = savedResults
    .map(
      (item) => `
        <article class="saved-card">
          <strong>${escapeHtml(item.candidate_name)}</strong>
          <span class="muted">${escapeHtml(item.role_name)} | ${item.overall_match_score}/100 | ${fitCategory(item)}</span>
        </article>
      `,
    )
    .join("");

  controls.classList.toggle("hidden", savedResults.length < 2);
  document.querySelector("#compare-a").innerHTML = savedResults
    .map((item) => `<option value="${escapeHtml(item.candidate_name)}">${escapeHtml(item.candidate_name)}</option>`)
    .join("");
  document.querySelector("#compare-b").innerHTML = savedResults
    .map((item, index) => `<option value="${escapeHtml(item.candidate_name)}" ${index === 1 ? "selected" : ""}>${escapeHtml(item.candidate_name)}</option>`)
    .join("");
  renderCompare();
}

function renderCompare() {
  if (savedResults.length < 2) return;
  const selected = [document.querySelector("#compare-a").value, document.querySelector("#compare-b").value].map((name) =>
    savedResults.find((item) => item.candidate_name === name),
  );
  document.querySelector("#compare-table").innerHTML = `
    <table>
      <thead><tr><th>Name</th><th>Selected role</th><th>Match score</th><th>Strongest area</th><th>Weakest area</th><th>Missing criteria count</th><th>Risk flags count</th></tr></thead>
      <tbody>
        ${selected
          .map(
            (item) => `
              <tr>
                <td>${escapeHtml(item.candidate_name)}</td>
                <td>${escapeHtml(item.role_name)}</td>
                <td>${item.overall_match_score}/100</td>
                <td>${escapeHtml(strongestRequirement(item))}</td>
                <td>${escapeHtml(weakestRequirement(item))}</td>
                <td>${missingCriteriaCount(item)}</td>
                <td>${item.risk_flags.length}</td>
              </tr>
            `,
          )
          .join("")}
      </tbody>
    </table>
  `;
}

document.querySelector("#run-screening").addEventListener("click", () => {
  const candidate = DEMO_CVS.find((item) => item.name === candidateSelect.value);
  currentAnalysis = scoreCv(
    candidate.name,
    candidate.text,
    roleSelect.value,
    splitRequirements(mustHaveInput.value),
    splitRequirements(niceToHaveInput.value),
  );
  renderAnalysis(currentAnalysis);
});

document.querySelector("#save-candidate").addEventListener("click", () => {
  if (!currentAnalysis) return;
  savedResults = savedResults.filter((item) => item.candidate_name !== currentAnalysis.candidate_name);
  savedResults.push(JSON.parse(JSON.stringify(currentAnalysis)));
  saveNotice.classList.remove("hidden");
  renderSaved();
});

document.querySelector("#export-toggle").addEventListener("click", () => {
  document.querySelector("#export-options").classList.toggle("hidden");
});

document.querySelector("#export-options").addEventListener("click", (event) => {
  const type = event.target.dataset.export;
  if (type) exportAnalysis(type);
});

roleSelect.addEventListener("change", renderRoleCriteria);
candidateSelect.addEventListener("change", renderCandidatePanel);
document.querySelector("#compare-a").addEventListener("change", renderCompare);
document.querySelector("#compare-b").addEventListener("change", renderCompare);

populateSelects();
