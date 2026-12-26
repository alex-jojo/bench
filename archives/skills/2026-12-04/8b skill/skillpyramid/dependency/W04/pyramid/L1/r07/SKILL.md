---
name: dependency-w04-r07
description: |
  Provisional Skill: Direct Tuning with Preexisting Calibration and Core Preparation
---

### Provisional Skill: Direct Tuning with Preexisting Calibration and Core Preparation  
**Purpose**  
Provide tuning of the unit using a preexisting calibrated fixture, optionally preceded by core preparation when required.  

**When to Use**  
- When `output:calibrate_bench` is present in starting_stock, allowing direct application of `tune_unit`.  
- When core preparation (via `treat_core → form_core`) is required as a prerequisite for tuning.  

**Inputs / Expected Context**  
- Starting stock with `output:calibrate_bench` (preexisting calibration).  
- Optional: Raw core material requiring `treat_core → form_core` sequence if core preparation is needed.  

**Workflow**  
1. [reuse skill: core-preparation-sequence | when: core preparation is required | provides: treated and formed core]  
2. Execute `tune_unit` directly using the preexisting `output:calibrate_bench` to produce `output:tune_unit`.  
3. Confirm availability of `output:tune_unit` via `inspect`.  

**Verification**  
- `inspect` confirms `output:tune_unit` is available.  
- `episode_completed_operations` lists `tune_unit` as completed.  

**Constraints / Guardrails**  
- Core preparation is optional and only executed if explicitly required by workflow.  
- Direct tuning bypasses unnecessary steps like `form_core` when calibration is preexisting.  
- Cannot apply `tune_unit` without `output:calibrate_bench`.  

**Output**  
- `output:tune_unit` as the final product, ready for delivery or further processing.
