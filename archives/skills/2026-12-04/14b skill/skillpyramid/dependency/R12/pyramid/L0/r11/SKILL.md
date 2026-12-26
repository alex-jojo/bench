---
name: dependency-r12-r11
description: |
  Provisional Skill: Prerequisite Validation for Expansion Operations
---

### Provisional Skill: Prerequisite Validation for Expansion Operations

**Established Observations:**
- In trajectory **R11**, attempting `expand_store` immediately after `index_accounts` and `load_dictionary` caused a **candidate_void** (terminal failure). This indicates that `expand_store` requires unmet prerequisites in this context.
- The worksheet's `available_outputs` before the failed `expand_store` call included only `account_index`, `base_worksheet`, and `dictionary_attached`, suggesting that **store group exposure** (a precondition for `expand_store`) was not yet achieved.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled Out**: Direct use of `expand_store` without prior exposure of the store group (e.g., via `map_lines` or `aggregate` dependencies) is invalid in this configuration. The failure in R11 confirms that `expand_store` cannot be applied in isolation to achieve `store_expanded`.
- **Untested**: Alternative sequences (e.g., `map_lines → aggregate → expand_store`) might satisfy prerequisites for `expand_store`, but this trajectory does not test them. The failure here does not exclude such paths.

**Applicability & Limitations:**
- This skill applies to **expansion operations** (e.g., `expand_store`, `expand_account`) that depend on prior processing steps. Always verify that the target group is "exposed" via intermediate steps (e.g., mapping, indexing, or aggregation).
- **Single-example caveat**: R11’s failure does not prove that all `expand_store` attempts must follow a specific sequence. Other trajectories might show valid paths, but this case rules out the tested sequence.
