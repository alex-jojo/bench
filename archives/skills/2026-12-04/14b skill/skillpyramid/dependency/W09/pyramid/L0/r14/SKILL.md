---
name: dependency-w09-r14
description: |
  Provisional Skill: Calibrate Fixture Prerequisites
---

### Provisional Skill: Calibrate Fixture Prerequisites

**Observed Rule:**  
To produce the calibrated fixture output (`output:calibrate_bench`), the `calibrate_bench` operation must be executed **before** other dependent steps (e.g., `assemble_unit`, `activate_joint`) that require its output. The trajectory shows that attempting `calibrate_bench` after unrelated processing (`treat_core`, `form_core`, etc.) resulted in irreversible failure due to a missing prerequisite.

**Applicability:**  
- The required output `output:calibrate_bench` is explicitly named in the work order.  
- The failure at step 5 confirms that `calibrate_bench` cannot be executed without prior calibration dependencies (unspecified in the tool description but implied by the terminal error).  
- The starting stock had no prior processing, so `calibrate_bench` must be the first operation to establish the fixture baseline.

**Unresolved Cases:**  
- The exact prerequisites for `calibrate_bench` are not documented in the tool definitions.  
- Alternative explanations (e.g., `calibrate_bench` requiring `output:shape_joint` or `output:treat_core`) remain untested in this instance.  

**Actionable Insight:**  
Prioritize `calibrate_bench` as the first operation in future tasks to avoid irreversible failure. Reuse its output for subsequent steps, and inspect available resources before proceeding.
