---
name: dependency-r03-r20
description: |
  Provisional Skill: Unlocking Source Rows via Period Expansion
---

### Provisional Skill: Unlocking Source Rows via Period Expansion

**Supported Rules & Observations:**
- **Expanding the period group (`expand_period`)** is necessary to make `source_rows` available on the worksheet. This was observed in trajectory **R20**, where `source_rows` appeared in `available_outputs` after step 3 (post-`expand_period`). 
- **Publication fails if `source_rows` is not the sole deliverable**. Despite `source_rows` being present after step 3, the agent proceeded with additional steps (`map_lines`, `aggregate`) and published after `store_totals` was generated. The terminal outcome (`task_success: false`) suggests that the deliverable may require **only** `source_rows` (not further processing like mapping or aggregation), and the extra steps may have unnecessarily consumed work units and calls.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Ruled out**: `source_rows` is not accessible without first expanding the period group. The trajectory confirms this dependency.
- **Untested**: Whether other expansions (e.g., `expand_store` or `expand_account`) are required for the deliverable. The trajectory did not test this, as `store_expanded` was already in `starting_stock` and `expand_account` was performed but not linked to the deliverable’s success.

**Unresolved Cases:**
- The failure to publish in R20 despite `source_rows` being present suggests **additional conditions** (e.g., formatting, completeness of `source_rows`, or other hidden prerequisites) may be required for publication. This example does not confirm whether `source_rows` alone suffices or if further steps (e.g., `map_lines`) are mandatory for the deliverable. Alternative explanations include:
  - The `source_rows` in `available_outputs` may not meet the deliverable’s quality criteria (e.g., missing fields like signed amounts).
  - The publication tool may require specific outputs (e.g., `mapped_rows`) alongside `source_rows`, even if not explicitly stated in the task.

**Applicability:**
- This rule applies to work orders where the deliverable explicitly requests `source_rows` and the worksheet requires period expansion to unlock them. It does not generalize to cases where the deliverable requires derived outputs (e.g., `mapped_rows` or `store_totals`).
