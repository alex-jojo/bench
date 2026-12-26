---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order. Treat observed routes as evidence for matching worksheet states, not as universal prerequisites or group orders.

## Plan backward from the deliverable
- Identify the output that must be present at publication. Use `starting_stock` and processing receipts to track what is available and which operations are already complete. Supplier operations count even if they are absent from this order's history.
- Before each processing call, check that the operation has not already been performed, that its output is needed for delivery or a prerequisite, and that its prerequisites are satisfied. Repeating an operation or calling it without a prerequisite voids the candidate. Take the shortest legal route through the missing steps.
- Inspect only when it can resolve uncertainty that changes the next action. Do not inspect merely to reconfirm stock or a tool receipt, and never use irreversible processing to probe an unknown prerequisite or group order.
- Publish as soon as the required output is present on the current worksheet. A successful intermediate step or a matching call count does not establish readiness. Mapping replaces `source_rows` with `mapped_rows`; aggregation replaces `mapped_rows` with `store_totals`.

## Apply the rules by deliverable
- **Expansion handoff:** If the requested expansion is already supplied, publish directly. Otherwise, open only the groups needed to reach it, one exposed outermost group at a time. For the observed base-only account handoff with a period → store → account layout, the route was `expand_period` → `expand_store` → `expand_account` → `publish`. Do not assume that layout on another worksheet.
- **Index-only handoff:** Reuse a supplied `account_index`. In the observed case with `period_expanded` and `store_expanded` supplied and the index missing, the route was `index_accounts` → `publish`. Do not add an account expansion or dictionary step to that route.
- **Dictionary-only handoff:** If `dictionary_attached` is missing and `account_index` is supplied, use `load_dictionary` → `publish`. If both are missing and the order reports two missing required outputs and a three-call minimum, `index_accounts` → `load_dictionary` → `publish` is the leading plan for that state, not proof of a universal dependency. Check it against the current order's evidence. Expand only for a confirmed prerequisite; exposed `source_rows` alone does not establish that dictionary loading is legal. Publish only with `dictionary_attached` present.
- **Source-posting register:** If `source_rows` is missing, open only the remaining exposed groups needed to reveal it. Publish with `source_rows` intact. Do not add dictionary work, mapping, or aggregation to this handoff.
- **Reporting-line detail:** Reuse supplied expansions, index, and dictionary outputs. If `mapped_rows` is missing, expose `source_rows` through any necessary remaining groups in their exposed order and complete only the missing index and dictionary steps on a route supported by the current worksheet. Then call `map_lines` and publish with `mapped_rows` intact; do not aggregate.
