(function () {
  "use strict";

  function escapeHtml(value) {
    return String(value ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderTracker(data) {
    const m = data.manuscript;
    const st = data.state;

    document.getElementById("paper-title").textContent = m.working_title;
    document.getElementById("research-question").textContent = m.primary_question;
    document.getElementById("current-abstract").textContent = m.current_abstract;
    document.getElementById("abstract-words").textContent =
      `${m.abstract_word_count} / ${m.abstract_word_limit} words`;
    document.getElementById("venue-badge").textContent = m.target_venues;

    document.getElementById("stage-pill").textContent =
      `Stage: ${st.stage} (${st.status})`;
    document.getElementById("budget-pill").textContent =
      `Modal: $${Number(st.actual_usd_total).toFixed(2)} / $${Number(m.modal_authorized_usd).toFixed(2)}`;
    document.getElementById("updated-pill").textContent =
      `Synced: ${data.generated_utc.slice(0, 19).replace("T", " ")} UTC`;

    document.getElementById("kpi-stages").textContent =
      `${st.completed_stages} / ${st.total_stages} stages`;
    document.getElementById("kpi-next-step").textContent = `Next: ${st.next_step}`;
    document.getElementById("kpi-budget").textContent =
      `$${Number(st.actual_usd_total).toFixed(2)} / $${Number(m.modal_authorized_usd).toFixed(2)}`;
    document.getElementById("kpi-budget-sub").textContent =
      `Remaining $${Number(st.remaining_authorized_usd).toFixed(2)} (Active cap $${m.modal_active_cap_usd} · Reserve $${m.modal_untouched_reserve_usd})`;
    document.getElementById("kpi-fits").textContent = `${st.total_planned_fits} fits`;
    document.getElementById("kpi-novelty").textContent =
      `E00 novelty records: ${data.novelty.length}`;

    // Gates
    const gatesEl = document.getElementById("gates-list");
    document.getElementById("gates-count").textContent = `${data.pending_gates.length} gates`;
    gatesEl.innerHTML = data.pending_gates
      .map(
        (g) => `
        <div class="gate-item">
          <div><strong>${escapeHtml(g.id)}</strong> · ${escapeHtml(g.stage)} · <code>${escapeHtml(g.status)}</code></div>
          <div class="muted">${escapeHtml(g.detail)}</div>
        </div>`
      )
      .join("");

    // Stages table
    document.getElementById("stages-tbody").innerHTML = data.stages
      .map(
        (s) => `
        <tr>
          <td><strong>${escapeHtml(s.id)}</strong><br><span class="muted">p.${escapeHtml(s.pages)}</span></td>
          <td><span class="status-chip status-${escapeHtml(s.status)}">${escapeHtml(s.status)}</span></td>
          <td>${escapeHtml(s.operation)}</td>
          <td><code>${escapeHtml(s.deliverable)}</code></td>
          <td>${escapeHtml(s.gate)}</td>
          <td>${escapeHtml(s.cpu_minutes)} / ${escapeHtml(s.t4_minutes)} / ${escapeHtml(s.l4_minutes)}</td>
          <td>$${escapeHtml(s.usd)} / <strong>$${Number(s.actual_usd).toFixed(2)}</strong></td>
        </tr>`
      )
      .join("");

    // Planned fits
    document.getElementById("fits-pills").innerHTML = data.planned_fit_summary
      .map(
        (f) =>
          `<span class="fit-chip"><strong>${escapeHtml(f.stage)}</strong> · ${escapeHtml(f.model)}: ${escapeHtml(f.fit_count)}</span>`
      )
      .join("");

    // Novelty table with live filter
    function renderNovelty(query) {
      const q = (query || "").trim().toLowerCase();
      const filtered = data.novelty.filter((row) =>
        Object.values(row).some((v) => String(v).toLowerCase().includes(q))
      );
      document.getElementById("novelty-tbody").innerHTML = filtered
        .map(
          (n) => `
          <tr>
            <td><strong>${escapeHtml(n.doi || n.preprint)}</strong><br><span class="muted">${escapeHtml(n.source_locator)}</span></td>
            <td>${escapeHtml(n.date)}<br><span class="muted">${escapeHtml(n.version)}</span></td>
            <td>${escapeHtml(n.sample)}<br><span class="muted">Target: ${escapeHtml(n.target)}</span></td>
            <td>${escapeHtml(n.features_asof)}<br><span class="muted">Split: ${escapeHtml(n.split)}</span></td>
            <td>${escapeHtml(n.metric)}</td>
            <td><strong>${escapeHtml(n.overlap)}</strong><br><span class="muted">${escapeHtml(n.action)}</span></td>
          </tr>`
        )
        .join("");
    }
    renderNovelty("");
    document.getElementById("novelty-filter").addEventListener("input", (e) => {
      renderNovelty(e.target.value);
    });

    // Modal budget bars
    const budgetRows = [
      ...data.stages
        .filter((s) => Number(s.usd) > 0)
        .map((s) => ({
          label: `${s.id} (${s.operation.slice(0, 18)}…)`,
          cap: Number(s.usd),
          spent: Number(s.actual_usd),
        })),
      { label: "Shared build/storage", cap: m.modal_shared_overhead_usd, spent: 0 },
      { label: "Untouched reserve", cap: m.modal_untouched_reserve_usd, spent: 0 },
    ];
    document.getElementById("budget-bars").innerHTML = budgetRows
      .map((b) => {
        const pct = m.modal_authorized_usd > 0 ? Math.min(100, (b.cap / m.modal_authorized_usd) * 100) : 0;
        return `
          <div class="bar-row">
            <span>${escapeHtml(b.label)}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${pct.toFixed(1)}%"></div></div>
            <span>Cap $${b.cap} · Spent $${b.spent.toFixed(2)}</span>
          </div>`;
      })
      .join("");

    // Token bars
    const totalTokens = Object.values(data.tokens).reduce((a, b) => a + Number(b), 0);
    document.getElementById("token-bars").innerHTML = Object.entries(data.tokens)
      .map(([phase, amt]) => {
        const pct = totalTokens > 0 ? (Number(amt) / totalTokens) * 100 : 0;
        return `
          <div class="bar-row">
            <span>${escapeHtml(phase)}</span>
            <div class="bar-track"><div class="bar-fill" style="width:${pct.toFixed(1)}%"></div></div>
            <span>${Number(amt).toLocaleString()} tok (${pct.toFixed(0)}%)</span>
          </div>`;
      })
      .join("");

    // Dependencies
    document.getElementById("deps-tbody").innerHTML = data.dependencies
      .map(
        (d) => `
        <tr>
          <td>${escapeHtml(d.repository)}</td>
          <td>${escapeHtml(d.release)}<br><span class="muted">${escapeHtml(d.commit)}</span></td>
          <td>${escapeHtml(d.license)}</td>
          <td>${escapeHtml(d.weight_terms)}</td>
          <td>${escapeHtml(d.verified_by)}</td>
          <td>${escapeHtml(d.notes)}</td>
        </tr>`
      )
      .join("");

    // Events
    document.getElementById("events-tbody").innerHTML = data.events.length
      ? data.events
          .slice()
          .reverse()
          .map(
            (ev) => `
            <tr>
              <td>${escapeHtml(ev.utc)}</td>
              <td><strong>${escapeHtml(ev.stage)}</strong></td>
              <td><code>${escapeHtml(ev.child_id)}</code></td>
              <td>${escapeHtml(ev.event)}</td>
              <td>$${escapeHtml(ev.reconciled_usd || "0.00")}</td>
              <td>${escapeHtml(ev.reason)}</td>
            </tr>`
          )
          .join("")
      : `<tr><td colspan="6" class="muted">No events recorded yet.</td></tr>`;
  }

  // Tab switcher
  document.querySelectorAll(".tab").forEach((btn) => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab").forEach((b) => b.classList.remove("active"));
      document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
      btn.classList.add("active");
      document.getElementById("tab-" + btn.dataset.tab).classList.add("active");
    });
  });

  if (window.RADIUSPFN_TRACKER) {
    renderTracker(window.RADIUSPFN_TRACKER);
  } else {
    fetch("tracker_data.json")
      .then((r) => r.json())
      .then(renderTracker);
  }
})();
