---
name: dependency-w03-r07
description: |
  Provisional Skill: Direct Tuning with Preexisting Calibrated Fixture
---

### Provisional Skill: Direct Tuning with Preexisting Calibrated Fixture  
**Supported Rule**: If the calibrated fixture output is already available in starting_stock, the tuning-station output (`output:tune_unit`) can be produced directly via the `tune_unit` tool without requiring additional processing steps.  
**Applicability**: Valid in cases where `output:calibrate_bench` is preexisting (as in this instance).  
**Observed Evidence**:  
- Step 2 directly used `tune_unit` to generate `output:tune_unit` without prior steps like `shape_joint`, `form_core`, or `treat_core`.  
- Inspection confirmed `output:calibrate_bench` was already present in starting_stock, eliminating the need for `calibrate_bench` processing.  
- Successful submission via `finish_work_order` validated the direct path.  

**Unresolved Cases**:  
- **Untested Possibility**: If `output:calibrate_bench` is missing, does `tune_unit` still function? The evidence does not address this scenario.  
- **Alternative Explanation**: The absence of other outputs (e.g., `shape_joint`, `form_core`) in `available_outputs` might reflect a fixed acceptance rule for this work order, not a universal dependency.  

**Caution**: This rule applies only to the specific conditions of this trajectory. A single example cannot establish an "always" or "never" rule.
