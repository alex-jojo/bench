---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Critical Workflow Steps
- **Validate prerequisite chains**: Complete account/period expansions before store expansion (tools like `expand_store` require prior expansions of parent groups)
- **Enforce operation sequence**: `index_accounts` → `load_dictionary` → `map_lines` → `expand_account` → `expand_store` → `expand_period` → `aggregate` (if totals are required)
- **Check output validity**: Always verify outputs match expected states before proceeding
- **Avoid premature expansions**: Expansions void candidates if dependencies are unmet

Before expanding any group:
1. Use `inspect` to confirm the group is exposed (check available_outputs for group-specific expanded markers)
2. Prioritize operations directly contributing to the target deliverable (e.g., `period_expanded` for period-related outputs)
3. Avoid unnecessary expansions that consume work units without contributing to the final output

### Tool Selection Guidelines
❌ Do not use `aggregate` for `mapped_rows` deliverables. Use `map_lines` to assign reporting lines after loading the dictionary.
❌ Assume `mapped_rows` does not satisfy `source_rows` requirements unless explicitly confirmed.

### Pre-Publish Checklist
- [ ] Confirm `dictionary_attached` exists via `inspect`
- [ ] Validate all grouping expansions (account/period/store) are complete
- [ ] Ensure no pending processing operations
- [ ] Use `inspect` to verify worksheet meets deliverable criteria


## New Section

## Critical workflow
1. Inspect initial state for missing outputs
2. Load `dictionary_attached` if absent
3. Expand required groups (period_expanded, account_expanded, store_expanded)
4. Map lines with `map_lines` to generate `mapped_rows`
5. Aggregate with `aggregate` to produce `store_totals`
6. Publish only when all required outputs are available