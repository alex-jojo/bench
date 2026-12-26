---
name: dependency-w04-r11
description: |
  Provisional Skill: Form Core Prerequisites
---

### Provisional Skill: Form Core Prerequisites

**Supported Rules:**
- The `form_core` tool requires the `output:calibrate_bench` to be present (observed in starting_stock and available during the failed attempt).
- The failure to execute `form_core` at step 4 indicates a **missing processing prerequisite** despite `output:calibrate_bench` being available. This suggests an unobserved dependency or input requirement for `form_core` beyond the calibrated fixture.

**Applicability:**
- The calibrated fixture (`output:calibrate_bench`) is a confirmed prerequisite for `form_core` but insufficient on its own. Other prerequisites (e.g., untreated core material, prior shaping, or tuning steps) may be required, though untested in this case.

**Unresolved Cases:**
- **Untested Possibility:** `form_core` might require additional inputs (e.g., `output:treat_core`, `output:shape_joint`) or a specific sequence of operations not validated here.
- **Evidence Rules Out:** The absence of `output:calibrate_bench` was not the cause of failure, as it was explicitly available in starting_stock and reported in available_outputs at step 4.

**Alternative Explanations:**
- The `tune_unit` operation (completed at step 2) may have introduced a conflicting state or resource exhaustion, though this is speculative. The error explicitly cites a missing prerequisite, not resource limits.
