---
name: dependency-r01-r18
description: |
  Provisional skill: Expand only as far as the handoff requires
---

## Provisional skill: Expand only as far as the handoff requires

Start from `starting_stock` and track `available_outputs` after each action. Reuse supplied outputs; repeating an operation or attempting one without its prerequisites can void the only candidate. Expand only the outermost remaining group. Skip `inspect` when the known state is enough: it costs a call even though it uses no work units. Publish only when the requested deliverable is present, because publication ends the order.

**What R18 establishes.** With `account_index` and `dictionary_attached` already supplied, `expand_period` followed by `expand_store` succeeded (steps 2–3, each `processing_completed`, reward +1). Publishing that state without `account_expanded` was rejected (step 4; `terminal.task_success: false`). The two expansions were valid progress, but they did not satisfy this account handoff. Step 1’s inspection revealed no additional outputs.

**What remains untested.** For the same starting state and layout, the likely four-call plan is `expand_period` → `expand_store` → `expand_account` → `publish`. It fits R18’s reported four-call minimum and three required new outputs, but neither account expansion nor publication after it was tested. The trace does not rule out another prerequisite or a different expansion order where the nesting differs.
