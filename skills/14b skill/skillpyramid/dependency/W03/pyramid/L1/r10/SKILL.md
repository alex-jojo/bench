---
name: dependency-w03-r10
description: |
  Provisional Skill: Assemble Product-Luma with Joint Activation and Shaping
---

### Provisional Skill: Assemble Product-Luma with Joint Activation and Shaping

**Supported Rules & Observations:**
- **Required Processing Steps:**  
  The trajectory confirms that `activate_joint` → `shape_joint` → `assemble_unit` are necessary to produce a qualified `product-luma` when starting stock includes `output:form_core` and `output:treat_core`. These steps were completed in sequence before submission via `finish_work_order`, which was accepted as valid.

- **Applicability:**  
  This sequence applies when the starting stock already contains `output:form_core` and `output:treat_core`, eliminating the need for `form_core` or `treat_core` processing. The assembly station (`assemble_unit`) directly produces the required product output.

- **Unresolved Cases:**  
  - **Untested Possibilities:**  
    Whether alternative sequences (e.g., reordering `shape_joint` and `activate_joint`, or using `package_unit`/`tune_unit` instead of `assemble_unit`) could also succeed.  
    Whether `calibrate_bench` or `deliver` might be required under different starting conditions (e.g., if starting stock lacked pre-treated cores).  

  - **Evidence-Ruled-Out Cases:**  
    - Repeating completed operations (e.g., re-running `activate_joint` after step 1) would scrap the workpiece, as per the "single-use processing" rule.  
    - Submitting before `assemble_unit` (e.g., after only `shape_joint`) would fail, as the terminal outcome shows `finish_work_order` succeeded *only after* all three steps were completed.  

**Preserved Alternatives:**  
The evidence does not exclude the possibility that other toolchains (e.g., involving `package_unit` or `tune_unit`) might meet acceptance rules in different configurations. This skill is specific to the observed dependency chain and starting conditions.

## Workflow
1. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing activate_joint | provides: prerequisite validation confirmation]
2. Execute `activate_joint` to produce `output:activate_joint`
3. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing shape_joint | provides: prerequisite validation confirmation]
4. Execute `shape_joint` to produce `output:shape_joint`
5. [reuse skill: prerequisite-validation-for-processing-steps | when: before executing assemble_unit | provides: prerequisite validation confirmation]
6. Execute `assemble_unit` to produce `product-luma`
7. Submit via `finish_work_order` after all steps complete

## Verification
Confirm validation confirmation from prerequisite-validation-for-processing-steps for each step, then verify `product-luma` availability in available_outputs

## Constraints / Guardrails
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece
- All dependencies must be explicitly validated before execution via prerequisite-validation-for-processing-steps
- Order matters: prerequisite steps must be completed in the correct sequence
- Missing prerequisites must be addressed before proceeding
