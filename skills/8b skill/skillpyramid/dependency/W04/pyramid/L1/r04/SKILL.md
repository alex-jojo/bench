---
name: dependency-w04-r04
description: |
  Provisional Skill: Joint Activation and Shaping for Product-Solis with Core Preparation
---

### Provisional Skill: Joint Activation and Shaping for Product-Solis  
**Supported Rules**:  
1. **Core Preparation**: Use `core-preparation-sequence` to produce `form_core` from raw materials when starting stock lacks pre-formed cores.  
2. **Joint Processing**: Activating and shaping joints (`activate_joint` → `shape_joint`) are required steps to meet product-solis acceptance rules.  
3. **Submission**: After completing `shape_joint`, use `finish_work_order` to submit the product, as no further processing (e.g., `assemble_unit`, `tune_unit`, `package_unit`) is needed in this case.  

**Applicability**:  
This sequence applies when the work order targets `product-solis` and starting stock lacks pre-formed cores. It assumes the acceptance rule for `product-solis` requires only the activated and shaped joint, along with the pre-existing cores.  

**Unresolved Cases**:  
- **Alternative Paths**: Other workflows (e.g., involving `assemble_unit` or `tune_unit`) might be valid in different configurations, but this trajectory rules out their necessity for the recorded conditions.  
- **Generalization**: This example does not establish whether `assemble_unit` or other steps are universally required for `product-solis` in all scenarios.  

**Observations**:  
- The trajectory successfully completed the work order by omitting steps like `assemble_unit`, suggesting these are non-essential here.  
- The `inspect` step confirmed the availability of `activate_joint` and `shape_joint` outputs, validating their role in the process.  
- The final submission via `finish_work_order` aligns with the target `product-solis`, indicating the required outputs were met.  

**Caveats**:  
- A single successful instance cannot confirm whether `assemble_unit` or other tools are always or never required.  
- The absence of errors in this trajectory does not preclude potential failures in other configurations with missing prerequisites.

## Workflow
1. [reuse skill: core-preparation-sequence | when: raw core material available | provides: form_core]  
2. Execute `activate_joint` to produce `output:activate_joint`.  
3. Execute `shape_joint` using the activated joint to produce `output:shape_joint`.  
4. Confirm `output:shape_joint` is available via `inspect` before submitting.  

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing).  
- No pre-existing `output:treat_core` or `output:form_core`.  
- Target work order for `product-solis`.  

## Verification
- `inspect` confirms `output:form_core` (from core-preparation-sequence) and `output:shape_joint` are present in `available_outputs`.  
- `episode_completed_operations` lists `core-preparation-sequence`, `activate_joint`, and `shape_joint` as completed.  

## Constraints / Guardrails
- Cannot omit `core-preparation-sequence` when raw core material is present.  
- Reusing this sequence avoids redundant processing in workflows requiring core preparation.  
- Does not include optional steps like calibration or tuning.
