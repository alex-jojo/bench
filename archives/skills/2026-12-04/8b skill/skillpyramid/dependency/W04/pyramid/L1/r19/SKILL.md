---
name: dependency-w04-r19
description: |
  Provisional Skill: Joint Activation and Unit Tuning with Core Preparation Reuse
---

### Provisional Skill: Joint Activation and Unit Tuning with Core Preparation Reuse  
**Supported Rules:**  
1. **Core Preparation:** Delegates `treat_core` → `form_core` to `core-preparation-sequence` (outputs `treat_core`, `form_core`).  
2. **Joint Activation and Shaping:** `activate_joint` → `shape_joint` must occur to generate functional joints (outputs `activate_joint`, `shape_joint`).  
3. **Tuning as a Required Step:** `tune_unit` is necessary to finalize unit adjustments (output `tune_unit`).  

**Observations Establish:**  
- The trajectory completed `treat_core`, `form_core`, `activate_joint`, `shape_joint`, and `tune_unit`, but omitted `assemble_unit` and `package_unit`.  
- The submission failed (`publication_rejected`) despite these steps, indicating **missing outputs** (e.g., `assemble_unit`, `package_unit`) or **incorrect order** of operations.  

**Untested Possibility:**  
- The product-luma acceptance rule may require **assembly and packaging** (`assemble_unit`, `package_unit`) as mandatory outputs, which were not executed in this trajectory.  

**Evidence Rules Out:**  
- The sequence `treat_core` → `form_core` → `activate_joint` → `shape_joint` → `tune_unit` is insufficient on its own to meet product-luma criteria.  

**Alternative Explanations:**  
1. **Missing Dependencies:** The required outputs for product-luma might include `assemble_unit` and `package_unit`, which were not performed.  
2. **Order Sensitivity:** The current sequence may violate hidden dependencies (e.g., `assemble_unit` must precede `tune_unit` or `package_unit`).  
3. **Tool Misapplication:** The `finish_work_order` tool was used prematurely, bypassing required intermediate steps.  

**Applicability:** This skill applies to work orders requiring core treatment, joint activation, and unit tuning, but **assembly and packaging** may be necessary for final product acceptance.

## Workflow  
1. [reuse skill: core-preparation-sequence | when: core material requires treatment and formation | provides: treated and formed core]  
2. Execute `activate_joint` to produce `output:activate_joint`.  
3. Execute `shape_joint` using the activated joint to produce `output:shape_joint`.  
4. Execute `tune_unit` to finalize adjustments (output `tune_unit`).  
5. Confirm all outputs are available via `inspect` before proceeding to final steps.  

## Constraints / Guardrails  
- Depends on `core-preparation-sequence` for core preparation; cannot execute without it.  
- Reusing this sequence avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or packaging.
