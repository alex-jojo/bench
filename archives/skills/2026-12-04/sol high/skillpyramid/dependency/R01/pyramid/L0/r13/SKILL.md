---
name: dependency-r01-r13
description: |
  Account handoff: follow the exposed groups
---

## Account handoff: follow the exposed groups

For a work order requesting `account_expanded`, reuse outputs in `starting_stock`, including any supplied `account_index`. Expand only the outermost remaining group, and publish once the original account codes are materialized. Don’t repeat processing or probe an uncertain prerequisite with a processing call: either mistake can void the only candidate. Inspect only when it can resolve a relevant uncertainty; it costs a call.

**What R13 establishes:** With `base_worksheet` and `account_index` supplied, `expand_period` succeeded (step 2, reward 1). Inspection confirmed `period_expanded` was the only new output (step 3). `expand_account` then irreversibly voided the candidate despite remaining calls and work units (step 4, reward 0). Thus, the supplied index plus period expansion was **not sufficient in that state**. No publication occurred, and `terminal.task_success` was false.

**What remains untested:** The terminal reported three required new outputs and a four-call minimum. That supports considering `expand_period` → `expand_store` → `expand_account` → `publish` if store is exposed next. R13 never tried `expand_store`, and the void receipt did not name the unmet condition. Treat store expansion as a plausible missing step, not a verified sequence or a universal prerequisite.
