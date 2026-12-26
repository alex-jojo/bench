---
name: dependency-w09-r19
description: |
  Provisional Skill: Product-Vela Assembly Workflow
---

### Provisional Skill: Product-Vela Assembly Workflow

**Observed Rules & Dependencies**  
- **Required Outputs**: The `product-vela` target necessitates at least `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:assemble_unit`, and `output:shape_joint` (all present in the failed attempt).  
- **Submission Failure**: Despite completing these steps, `finish_work_order` was rejected, indicating additional unmet requirements.  
- **Starting Stock**: The `treat_core` output was pre-existing, but `form_core` was redundantly executed (possibly unnecessary, but not disallowed).  

**Evidence-Ruled-Out Possibilities**  
- **Incomplete Acceptance Rule**: The trajectory confirms that the 5 steps executed (form_core → activate_joint → assemble_unit → shape_joint → finish_work_order) are insufficient for `product-vela` acceptance.  

**Untested Possibilities**  
- **Missing Final Steps**: The acceptance rule likely requires additional outputs (e.g., `output:package_unit` or `output:tune_unit`) or a `deliver` submission, which were not tested.  
- **Order Dependency**: The `assemble_unit` may require prior calibration (`calibrate_bench`) or tuning (`tune_unit`), though this is not explicitly enforced by the observed steps.  

**Alternative Explanations**  
- The `treat_core` pre-stock might have been invalid, necessitating a `form_core` → `treat_core` chain.  
- The `finish_work_order` tool may require explicit confirmation of all acceptance-rule outputs via `inspect` before submission.  

**Preserved Scope**  
- Avoid repeating `form_core` unless `treat_core` is invalidated.  
- Test if `package_unit` or `tune_unit` completes the acceptance rule.  
- Validate whether `deliver` (vs. `finish_work_order`) is the correct submission tool for `product-vela`.
