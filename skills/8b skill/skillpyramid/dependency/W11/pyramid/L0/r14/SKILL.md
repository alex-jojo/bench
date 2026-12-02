---
name: dependency-w11-r14
description: |
  Provisional Skill: Calibrate Bench Requires Treated Core and Assemble Unit Outputs
---

### Provisional Skill: Calibrate Bench Requires Treated Core and Assemble Unit Outputs

**Supported Rules**  
The `calibrate_bench` tool requires **treated_core** (already present in starting stock) and **assemble_unit** (produced in step 2) as prerequisites. These inputs must be available before initiating `calibrate_bench`. The failure in this trajectory suggests that the system detected a missing prerequisite, likely due to an incomplete dependency chain or misordered operations.  

**Observations**  
- **Starting Stock**: `treated_core` was pre-existing, but `form_core`, `assemble_unit`, and `activate_joint` were not.  
- **Completed Steps**:  
  1. `form_core` (produces `output:form_core`)  
  2. `assemble_unit` (produces `output:assemble_unit`)  
  3. `activate_joint` (produces `output:activate_joint`)  
- **Critical Failure**: `calibrate_bench` failed at step 4 with a `missing_processing_prerequisite` error, despite `treated_core` and `assemble_unit` being available.  

**Unresolved Cases**  
- **Untested Possibility**: `calibrate_bench` might require only `treated_core` (already present), making steps 1–3 unnecessary.  
- **Evidence Rules Out**: The system explicitly flagged a missing prerequisite, implying additional dependencies (e.g., `form_core` or `activate_joint`) not explicitly stated in the tool’s description.  

**Alternative Explanations**  
1. **Dependency Chain**: `calibrate_bench` may require a sequence like `treated_core → assemble_unit → form_core` (or vice versa), which was not fully satisfied.  
2. **Tool-Specific Logic**: The `calibrate_bench` tool might have hidden constraints (e.g., requiring specific order or combination of outputs) not documented in the tool’s description.  

**Recommendation**  
Prioritize `treated_core` and `assemble_unit` before invoking `calibrate_bench`. Avoid unnecessary steps like `form_core` or `activate_joint` unless their role in the dependency chain is confirmed.
