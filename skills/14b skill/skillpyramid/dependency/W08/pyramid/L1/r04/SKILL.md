---
name: dependency-w08-r04
description: |
  Provisional Skill: Shape Joint Output Production with Calibration Reuse
---

### Provisional Skill: Shape Joint Output Production with Calibration Reuse

**Supported Rules:**
- The `shape_joint` tool produces the required `output:shape_joint` when executed, provided the prerequisite `output:activate_joint` is already present in the starting stock (as confirmed by the initial inspection).
- Submission via `finish_work_order` succeeds immediately after producing the required output, without needing additional processing steps.
- [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]

**Applicability:**
- This sequence applies when the target is `output:shape_joint` and the starting stock includes `output:activate_joint`. No other tools (e.g., `calibrate_bench`, `treat_core`) are required for this specific goal, though `calibrate-bench` is reused as a foundational prerequisite in broader workflows.

**Unresolved Cases:**
- The evidence does not test whether other operations (e.g., `inspect` after `shape_joint`) are strictly necessary or if `finish_work_order` could be called directly after `shape_joint` without the second inspection. 
- Alternative paths involving redundant steps (e.g., reusing `inspect` for validation) remain plausible but untested in this case.

**Observations:**
- The trajectory confirms that `shape_joint` completes successfully with one work unit spent and that submission is valid once the target output is available. 
- No conflicts or failures were observed in this specific execution.
