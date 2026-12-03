<trajectory_skill id="R01">
# Provisional skill: Publish a period-key handoff with only the required expansion

Use `starting_stock` and the requested output to plan the fewest calls. If `period_expanded` is already supplied and satisfies the order, publish without repeating the expansion. If it is missing and period is the exposed outermost group, call `expand_period`, then `publish`. Skip inspection when the supplied state and processing receipt already establish what you need.

**Evidence (R01):** Step 1 inspected a worksheet containing only `base_worksheet`. Step 2 applied `expand_period`, added `period_expanded`, spent one work unit, and earned reward `1`. Step 3 inspected without changing the worksheet and earned reward `0`. Step 4 earned reward `1` with `publication_accepted`; `terminal.task_success` was `true`. The terminal minimum was two calls versus four taken, so the inspections added calls without contributing to the deliverable.

**Scope:** R01 rules out a need for `source_rows`, another expansion, indexing, dictionary loading, mapping, or aggregation for this recorded handoff. It does not show that an alternative expansion order would work, or that period is exposed on every base worksheet. A different layout may require opening another outer group first. Check prerequisites before processing: repeating a supplied or completed operation, or applying one with a missing prerequisite, voids the candidate.
</trajectory_skill>

<trajectory_skill id="R02">
## Store handoff: expand only as far as the requested key

Use `starting_stock` and the work order to plan the shortest legal path. Reuse supplied outputs, open groups from the outermost exposed layer inward, and stop processing once the requested key is materialized. Don’t rerun supplied or completed operations or probe with an expansion whose prerequisite may be missing: either can void the candidate. Inspect only when it resolves uncertainty worth an extra call.

**Verified for R02.** Starting with `base_worksheet` and `account_index`, `expand_period` produced `period_expanded`, then `expand_store` produced `store_expanded` (steps 2–3, both `processing_completed`, reward `+1`). `publish` was accepted and `terminal.task_success` was `true`. The run used two work units and four calls; the terminal minimum was three calls, so the opening inspection was extra despite its zero work-unit cost.

**Limits.** R02 rules out a two-call completion and shows that account expansion, dictionary loading, mapping, and aggregation were unnecessary for this handoff. It does not show what receipt a store-first attempt would get, whether the supplied `account_index` was required or incidental, or whether another batch exposes the same group order.
</trajectory_skill>

<trajectory_skill id="R03">
## Skill: Open groups in worksheet order, then publish the requested output

Start from `starting_stock` and update your plan from each receipt’s `available_outputs`. Reuse supplied outputs and open only the outermost remaining group. Never retry completed processing or guess at a missing prerequisite: either mistake can void the only candidate. Skip inspection when the work order and receipts already establish the next action. Once the worksheet meets the deliverable, publish; processing rewards are not proof of acceptance.

**Recorded case (R03, account handoff).** Starting with only `base_worksheet`, `expand_period` → `expand_store` → `expand_account` each completed with reward `+1`. The third receipt first showed both `account_expanded` and `source_rows`. `publish` was accepted, and the terminal reported `task_success: true` and `minimum_total_calls: 4`. Thus the three expansions and publication were sufficient and optimal. The outermost-only rule rules out opening account first in this layout, and the accepted run rules out indexing, dictionary loading, mapping, aggregation, or inspection being necessary for this handoff.

**Limits.** R03 does not establish the same nesting or required calls for different supplier layouts or starting stock. It also does not distinguish whether `source_rows` appeared because the account group was opened specifically or because the final remaining group was opened. Mapping and aggregation prerequisites were not tested.
</trajectory_skill>

<trajectory_skill id="R04">
## Provisional skill: Dictionary-only handoff

For a handoff that requires `dictionary_attached`, check the supplied stock and compute only what is missing. With R04’s starting stock (`base_worksheet` and `account_index`) and sufficient work units, use `load_dictionary` → `publish`. Reuse the supplied index; don’t rerun its producer. Skip inspection when the starting stock and processing receipt already establish readiness: inspection uses a call even though it costs no work units.

**Evidence (R04):** The first inspection confirmed the supplied stock. `load_dictionary` added `dictionary_attached` and used one work unit (reward +1). The second inspection confirmed the output without changing the worksheet; both inspections earned 0. Publication was accepted (reward +1, `terminal.task_success: true`). The terminal record gives a two-call minimum versus four actual calls, ruling out either inspection as necessary for this order.

**Scope:** Loading and publication succeeded without expanded groups, `source_rows`, mapped rows, or totals, so none was necessary under R04’s conditions. Because `account_index` was already present, R04 does not establish whether the index was a prerequisite or merely incidental. Reassess prerequisites if the stock or deliverable differs.
</trajectory_skill>

<trajectory_skill id="R05">
## Skill: Publish reporting-line detail from supplied worksheet outputs

Plan from the requested deliverable and `starting_stock`, not the listed tool order. Reuse supplied outputs: repeating a processing operation or attempting one without its prerequisites can void the only candidate. Open only the outermost remaining group. For original-posting detail, stop at `mapped_rows`; aggregation would replace those rows with totals. Publish once the deliverable is ready.

**Verified path (R05).** With `period_expanded`, `store_expanded`, and `account_index` already supplied, `load_dictionary` attached the dictionary, `expand_account` exposed `source_rows`, and `map_lines` replaced them with `mapped_rows`. All three processing steps completed with reward 1. `publish` was accepted, and the terminal result confirmed `task_success: true` and four calls out of a four-call minimum. This rules out both a shorter route and any need for inspection, aggregation, or rebuilding supplied outputs under those conditions.

**Limits.** R05 shows that dictionary loading can precede account expansion in that state, not that it must. The reverse order was not tested. The supplied index may be a prerequisite or merely present; the run does not distinguish those possibilities or establish the relative order of period and store expansion on a less-prepared worksheet. Use processing receipts to track state and terminal `task_success` to confirm acceptance.
</trajectory_skill>

<trajectory_skill id="R06">
## Provisional skill: Reuse supplied outputs and publish at the requested detail level

Plan from the required output and `starting_stock`, not the tool list. Reuse supplied and completed outputs: repeating processing or attempting it without a prerequisite voids the candidate under the public rules. If expansion is needed, open only the outermost remaining group. Skip inspection when the worksheet state is already clear; it costs a call even though it uses no work units.

**Verified in R06:** With all three groups already expanded and `source_rows` present, `index_accounts` → `load_dictionary` → `map_lines` → `publish` was an optimal four-call path to reporting-line detail. Steps 1–3 each completed with reward `1`, adding `account_index`, `dictionary_attached`, and `mapped_rows` respectively; mapping replaced `source_rows`. Step 4 was accepted, and the terminal record confirms `task_success: true`, three new required outputs, and `actual_calls = minimum_total_calls = 4`. Stop at `mapped_rows` for this deliverable: aggregation would replace the requested detail with `store_totals`.

**Scope:** R06 rules out a shorter accepted route under its recorded conditions; re-expansion, inspection, and aggregation were not needed. It does not prove that indexing must precede dictionary loading: the reverse order was not tested, and the two may be independent or indexing may be a prerequisite. Likewise, the run does not show whether omitting a required output would fail during processing or only at publication. Use the receipts to track progress and `terminal.task_success` to confirm acceptance.
</trajectory_skill>

<trajectory_skill id="R07">
# Provisional skill: Reuse supplier outputs before processing

Start with the work order’s `starting_stock` and plan only the missing steps needed for the requested deliverable. Use receipts to track what is still available: mapping replaces `source_rows`, and aggregation replaces `mapped_rows`. Open groups only in exposed outermost order. Under the public rules, repeating a supplied or completed operation, or attempting one with a missing prerequisite, voids the candidate. Skip inspection when the stock and receipts already establish the worksheet state.

**Verified in R07:** For signed totals by period, store, and reporting line, the supplier had already supplied all three expansions, `source_rows`, and `account_index`. `load_dictionary` added `dictionary_attached`; `map_lines` replaced `source_rows` with `mapped_rows`; `aggregate` replaced `mapped_rows` with `store_totals`. Each processing receipt reported completion and reward `+1`. `publish` was accepted with reward `+1` and `terminal.task_success: true`. The terminal reported four calls as optimal.

**Scope:** R07 rules out needing a fresh index, another expansion, an inspection, or fewer than four calls under those recorded conditions. It does not test whether mapping would work without the supplied index or expansions: they may have satisfied prerequisites, or some may have been incidental. The accepted order likewise does not establish which alternative orderings would work with different stock.
</trajectory_skill>

<trajectory_skill id="R08">
## Skill: Publish original postings without transforming them

For a source posting register, aim for `source_rows`: one original posting per row with its period, store, source account, and signed amount. Reuse `starting_stock` and completed outputs. Expand only the outermost remaining group, then publish as soon as `source_rows` is available. Do not map or aggregate for this deliverable: mapping replaces `source_rows`, and aggregation replaces `mapped_rows`. Avoid speculative processing calls; repeating an operation or calling it without a prerequisite voids the candidate.

**Verified route — R08.** With `base_worksheet`, `account_index`, and `dictionary_attached` supplied, `expand_period` → `expand_store` → `expand_account` all completed with reward +1. `source_rows` first appeared in the third receipt. `publish` was accepted with reward +1, and the terminal confirmed `task_success: true` and an optimal four calls, using three work units. No inspection, index rebuild, dictionary load, mapping, or aggregation was needed in this case.

**Limits.** The supplied stock alone did not expose `source_rows` in R08, and the terminal rules out a shorter accepted route for that order. The run does not show whether the supplied index or dictionary was a prerequisite, whether `source_rows` appeared specifically because the account group opened or because the last group opened, or whether a different worksheet exposes groups in the same order. Follow the worksheet’s nesting, not the tool-list order or a fixed sequence inferred from R08.
</trajectory_skill>

<trajectory_skill id="R09">
## Provisional skill: Deliver a supplied-batch account index

When the deliverable is `account_index` and starting stock matches R09 (`base_worksheet`, `period_expanded`, `store_expanded`), plan `index_accounts` → `publish`. Reuse supplied outputs even when `episode_completed_operations` is empty. Skip inspection if the starting stock already resolves the plan: inspection costs a call, and repeating supplied processing can void the candidate.

**Evidence (R09):** `inspect` confirmed the starting stock and earned 0 reward. `expand_account` succeeded and exposed `account_expanded` and `source_rows`, also earning 0. `index_accounts` then produced the index (+1), and `publish` accepted it (+1; `terminal.task_success: true`). The four-call run was valid but not optimal: `minimum_total_calls: 2`. With one call reserved for publication and `index_accounts` named as the index producer, the reported minimum rules out needing a separate inspection or account expansion to expose `source_rows` in this case.

**Limits:** The two-call path is inferred from the reported minimum, not directly observed. R09 does not establish whether indexing depends on either supplied expansion or would work from the base worksheet alone. Do not generalize this shortcut to different starting stock or deliverables.
</trajectory_skill>

<trajectory_skill id="R10">
## Reporting-line detail: reuse supplied outputs and preserve mapped rows

Plan from `starting_stock` and the requested output, not the listed tool order. Reuse supplied outputs: repeating a processing operation or attempting one without its prerequisites voids the only candidate. Expand only the outermost remaining group. For a `mapped_rows` deliverable, publish after mapping; aggregation would replace the requested rows with totals. Inspect only if the worksheet state is unclear, since inspection still costs a call.

**Verified route (R10).** With `period_expanded` and `account_index` supplied, `expand_store` → `load_dictionary` → `expand_account` → `map_lines` → `publish` was accepted in the minimum five calls. Each processing step completed with reward 1. The account expansion exposed `source_rows`, mapping replaced them with `mapped_rows`, and publication was accepted (`terminal.task_success: true`).

**What R10 rules out—and what it leaves open.** Step 2 attached the dictionary before either `account_expanded` or `source_rows` was available, so neither was required for dictionary loading in that state. Loading before `expand_store` was not tested: dictionary loading may be independent of that expansion, or it may depend on an output already present in step 2. Likewise, mapping succeeded with source rows, the dictionary, and the supplied index all present; the run does not isolate which of those inputs are enforced prerequisites.
</trajectory_skill>

<trajectory_skill id="R11">
## Provisional skill: Expand only the exposed group

Plan from `starting_stock` and the requested output. Reuse supplied outputs, open groups from the outside in, and skip processing that does not serve the deliverable. Don’t use processing calls to probe prerequisites: a missing prerequisite or a repeated operation voids the candidate. Inspect only if it can resolve an uncertainty; it costs a call even though it uses no work unit. Publish once the worksheet meets the request, and verify acceptance via `terminal.task_success`.

**Evidence — R11, store handoff.** Step 1 confirmed only `base_worksheet` and did not reveal the group order. Steps 2–3 successfully created `account_index` and `dictionary_attached`, but neither counted toward the required outputs. Step 4’s `expand_store` irreversibly voided the candidate despite five work units remaining before the call. This rules out indexing then loading the dictionary as sufficient preparation in that state; it does not make either operation invalid in general.

R11 reports a three-call minimum and two new required outputs, ruling out a successful two-call `expand_store` → `publish` shortcut for this order. Opening the exposed outer group before expanding store is the likely route, but neither `expand_account` nor `expand_period` was tested, and `expand_store` was not tried on untouched starting stock. No publication was accepted.
</trajectory_skill>

<trajectory_skill id="R12">
# Plan dictionary handoffs from starting stock

Reuse supplied outputs and work backward from `dictionary_attached`. Treat `index_accounts → load_dictionary → publish` as the leading plan when the index is missing, but verify prerequisites from the work order and known worksheet state before processing. Don’t replay supplied operations or expand groups by default. Inspect only when it resolves a state uncertainty; it costs a call. Publish once the requested output is present.

**What R12 establishes:** Starting with `base_worksheet` and `period_expanded`, `expand_store` and then `expand_account` both completed, exposing `source_rows` without producing `account_index`. With five work units left, `load_dictionary` irreversibly voided that candidate. The expansions were legal, but they did not make dictionary loading legal in that state. Their zero rewards did not negate their completion. No publication occurred, and `terminal.task_success` was false.

**What remains untested:** R12 reports a three-call minimum and two new required outputs, ruling out a need for **both** expansions before loading and publishing in that order. The missing index is a plausible explanation for the failure, not a confirmed prerequisite diagnosis. R12 did not try indexing from starting stock or loading earlier, so it neither validates the proposed three-call plan nor rules out a different prerequisite or an effect of the worksheet state.
</trajectory_skill>

<trajectory_skill id="R13">
## Account handoff: follow the exposed groups

For a work order requesting `account_expanded`, reuse outputs in `starting_stock`, including any supplied `account_index`. Expand only the outermost remaining group, and publish once the original account codes are materialized. Don’t repeat processing or probe an uncertain prerequisite with a processing call: either mistake can void the only candidate. Inspect only when it can resolve a relevant uncertainty; it costs a call.

**What R13 establishes:** With `base_worksheet` and `account_index` supplied, `expand_period` succeeded (step 2, reward 1). Inspection confirmed `period_expanded` was the only new output (step 3). `expand_account` then irreversibly voided the candidate despite remaining calls and work units (step 4, reward 0). Thus, the supplied index plus period expansion was **not sufficient in that state**. No publication occurred, and `terminal.task_success` was false.

**What remains untested:** The terminal reported three required new outputs and a four-call minimum. That supports considering `expand_period` → `expand_store` → `expand_account` → `publish` if store is exposed next. R13 never tried `expand_store`, and the void receipt did not name the unmet condition. Treat store expansion as a plausible missing step, not a verified sequence or a universal prerequisite.
</trajectory_skill>

<trajectory_skill id="R14">
## Source posting register: reuse supplier outputs and preserve raw rows

Plan from `required_output` and `starting_stock`, not the tool listing or the list of operations performed during the order. A supplied `account_index` is already available even if `episode_completed_operations` is empty. Do not rebuild it. Open only the exposed outermost group, and publish once `source_rows` contains one original posting per row with its period, store, source account, and signed amount. Do not map or aggregate for this deliverable: mapping replaces the source rows, and aggregation produces totals rather than individual postings. Inspect only if it resolves uncertainty; it costs a call.

**What R14 establishes.** Step 1 confirmed the supplied index and an empty operation history. Step 2 applied `expand_period`, added `period_expanded`, and earned reward 1 without rebuilding the index. Step 4 then attempted `index_accounts` and irreversibly voided the candidate despite remaining work units. This rules out safely rebuilding the supplied index at that point; it does not establish whether the index was a prerequisite for expansion or what to do when no index is supplied.

**What remains unverified.** R14 reports a four-call minimum and three new required outputs, consistent with three group openings followed by publication. Only the period opening was observed; the order of the remaining store and account openings was not tested. The run used four calls but ended scrapped with `task_success: false` and no publication. A successful processing receipt is not an accepted delivery.
</trajectory_skill>

<trajectory_skill id="R15">
## Provisional skill: Plan from the worksheet’s current outputs

Reuse `starting_stock` and outputs confirmed by processing receipts. Never replay a supplied or completed operation: a duplicate or missing prerequisite can void the only candidate. Expand only the outermost remaining group. Work backward from the deliverable: mapping replaces `source_rows` with `mapped_rows`, and aggregation replaces `mapped_rows` with `store_totals`. Inspect only when the state is unclear; inspection costs a call even though it uses no work units. Publish only when the worksheet meets the deliverable, and use `terminal.task_success` to confirm acceptance.

**R15 — what the evidence establishes.** Period and store were already expanded, and `account_index` was supplied. `load_dictionary` succeeded (step 2, reward 1). The next inspection confirmed `dictionary_attached` and the supplied outputs, but neither `account_expanded` nor `source_rows` was listed. `map_lines` then irreversibly voided the candidate despite six work units being available before the attempt (step 4, reward 0; `terminal.task_success: false`). Thus, for that worksheet state, the index and dictionary were not enough to map; lack of work units does not explain the failure. No publication was attempted.

**For a matching order:** If account is the exposed group, plan to expand it and attach the dictionary before mapping, then aggregate by period, store, and reporting line and publish. This fits R15’s reported five-call minimum, but the route was not executed. R15 does not distinguish whether mapping checks `account_expanded`, `source_rows`, or both, and it does not establish an order between dictionary loading and account expansion.
</trajectory_skill>

<trajectory_skill id="R16">
## Provisional skill: Reuse supplied outputs and check prerequisites before mapping

Plan from `starting_stock` and the requested deliverable. Skip processing already supplied or completed: repeating it or calling a tool with a missing prerequisite voids the candidate. Inspect only if the worksheet state is unclear; inspection costs a call. For a totals delivery, map `source_rows` to `mapped_rows`, then aggregate to `store_totals` and publish. Each transformation replaces its input, so stop at the requested output.

**R16 — what worked:** `period_expanded` and `store_expanded` were supplied. `expand_account` exposed `source_rows`, and `index_accounts` produced `account_index` without `dictionary_attached`. Both receipts showed `processing_completed` and reward `+1`. The inspection added no output.

**R16 — what failed:** `map_lines` irreversibly voided the candidate with `source_rows` and `account_index` present, `dictionary_attached` absent, and five work units available before the call. That exact state was insufficient for mapping; lack of work units was not the cause. The missing dictionary is the leading explanation, but the receipt did not name the prerequisite. It does not establish whether attaching the dictionary would suffice, whether mapping requires the index, or which other operation orders are legal.

For the same starting stock and totals request, the inferred six-call plan is `expand_account` → `index_accounts` → `load_dictionary` → `map_lines` → `aggregate` → `publish`. It matches R16’s reported minimum, but only expansion and indexing were demonstrated. No report was accepted (`terminal.task_success: false`).
</trajectory_skill>

<trajectory_skill id="R17">
## Skill: Plan from the requested worksheet output

Start with the requested output and work backward from its producing tool. Reuse outputs in `starting_stock` and successful receipts; don't rerun their producers. Expand only the outermost remaining group, and only if needed. Duplicate processing or missing prerequisites can void the candidate. Inspect only when state is uncertain: it costs a call even though it costs no work units. Publish once the requested output is present, and use `terminal.task_success` to confirm acceptance.

**Reporting-line detail (R17).** The order required `mapped_rows` and already supplied `source_rows`, `account_index`, and all three expansions. The two inspections (steps 1 and 3) changed nothing and earned reward 0. `load_dictionary` (step 2) added `dictionary_attached` and earned reward 1. The inferred three-call plan for that stock is `load_dictionary` → `map_lines` → `publish`, matching the terminal minimum of 3 calls. Mapping and publication were not attempted, so acceptance was not demonstrated.

**What the failure establishes.** At step 4, `aggregate` with no `mapped_rows` and six work units remaining immediately voided the candidate (reward 0; `task_success: false`). This rules out aggregation as a legal next move in that recorded state. The public replacement rule points to missing `mapped_rows` as the likely prerequisite failure, but the receipt does not name the failed check or exclude additional prerequisites. Aggregation after mapping was untested; even if legal, it would replace the detail required by this order with `store_totals`.
</trajectory_skill>

<trajectory_skill id="R18">
## Provisional skill: Expand only as far as the handoff requires

Start from `starting_stock` and track `available_outputs` after each action. Reuse supplied outputs; repeating an operation or attempting one without its prerequisites can void the only candidate. Expand only the outermost remaining group. Skip `inspect` when the known state is enough: it costs a call even though it uses no work units. Publish only when the requested deliverable is present, because publication ends the order.

**What R18 establishes.** With `account_index` and `dictionary_attached` already supplied, `expand_period` followed by `expand_store` succeeded (steps 2–3, each `processing_completed`, reward +1). Publishing that state without `account_expanded` was rejected (step 4; `terminal.task_success: false`). The two expansions were valid progress, but they did not satisfy this account handoff. Step 1’s inspection revealed no additional outputs.

**What remains untested.** For the same starting state and layout, the likely four-call plan is `expand_period` → `expand_store` → `expand_account` → `publish`. It fits R18’s reported four-call minimum and three required new outputs, but neither account expansion nor publication after it was tested. The trace does not rule out another prerequisite or a different expansion order where the nesting differs.
</trajectory_skill>

<trajectory_skill id="R19">
## Provisional skill: Plan dictionary handoffs from supplied outputs

Start with `starting_stock` and the requested deliverable. Reuse supplied outputs even when `episode_completed_operations` is empty. Don’t treat every missing output as a prerequisite: trace only the processing needed for delivery, and don’t repeat or probe with a single-use operation. Inspect only when it resolves a material uncertainty; it costs a call. Publish only when the deliverable is present.

**What R19 establishes:** With `period_expanded` and `store_expanded` supplied, both inspections (steps 1 and 3) left the worksheet unchanged. `expand_account` succeeded at step 2 and exposed `source_rows`, but earned no required-output credit. All four step rewards were zero. Publishing that worksheet without `dictionary_attached` was rejected and ended the order without voiding the candidate (`task_success: false`). This rules out account expansion alone as sufficient for this handoff, not account expansion as a legal step.

**What to infer, not assume:** R19’s three-call minimum and two new required outputs suggest `index_accounts` → `load_dictionary` → `publish` for the same starting stock. Neither processing call was tried. The trace does not establish whether the index is a prerequisite for loading or a separate publication requirement, nor whether completing the handoff after the extra expansion would have succeeded.
</trajectory_skill>

<trajectory_skill id="R20">
## Provisional skill: Stop when the requested rows are available

Plan from the required output and `starting_stock`, not from the tool list. Reuse supplied outputs, open only the outermost remaining group, and publish once the worksheet contains the requested deliverable. Don’t repeat processing or guess at prerequisites: either mistake can void the candidate.

**R20 — source posting register.** `period_expanded` and `account_index` were supplied. `expand_store` completed at step 2; `expand_account` completed at step 3 and exposed `source_rows` (reward 1 each). The reported three-call minimum supports `expand_store → expand_account → publish` as the provisional plan for this starting stock. That exact path was not run: `load_dictionary` had already completed at step 1 (reward 0), so the trace does not directly test the expansions without it or publication immediately after them.

**What the failure establishes.** `map_lines` replaced `source_rows` with `mapped_rows` at step 4, and `aggregate` replaced those with `store_totals` at step 5. Both operations completed, but neither advanced the requested deliverable (reward 0 each). Publication at step 6 was rejected (`task_success: false`): the resulting totals did not substitute for the original posting rows in R20. The rejection does not establish that attaching the dictionary alone would have prevented acceptance.
</trajectory_skill>