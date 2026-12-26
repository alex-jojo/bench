---
name: dependency-r08-r08
description: |
  Provisional Skill: Expanding Period, Account, and Store Groups Enables Source Rows for Publication
---

### Provisional Skill: Expanding Period, Account, and Store Groups Enables Source Rows for Publication

**Supported Rules:**
- **Expanding period, account, and store groups** (via `expand_period`, `expand_account`, `expand_store`) **unlocks** the `source_rows` required for the deliverable. This was observed in trajectory **R08**, where these expansions made `source_rows` available, enabling successful publication without needing `map_lines` or `aggregate`.
- **Publication is valid** when `source_rows` are present, even if other outputs like `mapped_rows` or `store_totals` are missing. The terminal outcome in R08 confirms this.

**Applicability:**
- This sequence applies when the **target deliverable** is to "deliver one original posting per row with its period, store, source account, and signed amount" (as in R08's `work_order_id`: `ledger-r08-training-08`).
- Assumes **starting_stock** includes `account_index` and `dictionary_attached`, which were present in R08 and likely pre-enable group expansions.

**Unresolved Cases:**
- **Untested possibilities**: Whether `source_rows` could also be generated via `map_lines` or if `index_accounts`/`load_dictionary` are ever required for this deliverable. R08's success does not rule these out but suggests they may be redundant here.
- **Alternative explanations**: The availability of `source_rows` after expansions might depend on the supplier's base worksheet structure, which is not fully specified. Other trajectories might require different steps if the base data is incomplete.

**Caveats:**
- A single example (R08) **cannot establish an "always" rule**. This skill is provisional and context-dependent on the worksheet's initial state and deliverable requirements.
