---
name: dependency-w04-r18
description: |
  Provisional Skill: **Assemble and Package Units for Product-Solis Acceptance**
---

### Provisional Skill: **Assemble and Package Units for Product-Solis Acceptance**

**Observed Conditions:**  
- The trajectory completed [reuse skill: core-processing | when: core-processing required | provides: form_core, treat_core], producing outputs `output:treat_core`, `output:form_core`, `output:tune_unit`, and `output:activate_joint`.  
- The submission via `finish_work_order` failed with `publication_rejected`, indicating the required `product-solis` output was not met.  
- The starting stock included `output:calibrate_bench` but no other pre-existing outputs.  

**Supported Rules:**  
1. **Required Outputs for Product-Solis:** The acceptance rule for `product-solis` likely requires outputs from both core-processing (`form_core`, `treat_core`) and unit-assembly (`assemble_unit`, `package_unit`). The trajectory omitted `assemble_unit` and `package_unit`, which may be prerequisites for `product-solis`.  
2. **Order of Operations:** Core-forming/treatment (`form_core`, `treat_core`) and unit-tuning (`tune_unit`) were completed before attempting submission, but assembly and packaging were not executed.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The trajectory confirms that `finish_work_order` alone cannot finalize the product without all required outputs. The failure to include `assemble_unit` and `package_unit` likely caused the rejection.  
- **Untested:** Whether `product-solis` requires additional steps (e.g., `shape_joint`, `activate_joint`) beyond the core and unit processing. The trajectory included `activate_joint` but not `assemble_unit` or `package_unit`, leaving ambiguity about their necessity.  

**Alternative Explanations Preserved:**  
- The acceptance rule for `product-solis` might require a subset of the observed outputs (e.g., only `form_core` and `treat_core`), but the failure suggests other dependencies exist.  
- The `tune_unit` step may have failed silently (reward=0), but the observation marked it as `processing_completed`, so this remains unresolved.  

**Applicability:**  
This skill applies to tasks requiring `product-solis` when core-processing and unit-tuning steps are complete but assembly and packaging are untested. Prioritize inspecting available outputs and verifying acceptance rules before submission.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`

## Workflow
1. [reuse skill: core-processing | when: core-processing required | provides: form_core, treat_core]
2. Execute `tune_unit` to produce `output:tune_unit`
3. Execute `activate_joint` to produce `output:activate_joint`
4. Execute `assemble_unit` to produce `output:assemble_unit`
5. Execute `package_unit` to produce `output:package_unit`
6. Submit via `finish_work_order` for `product-solis` acceptance

## Verification
- Confirm `output:assemble_unit` and `output:package_unit` are present in available_outputs
- Ensure all required outputs for `product-solis` are met before submission
- Verify no repeated processing attempts on core-processing steps (would scrap workpiece)

## Constraints / Guardrails
- Repeating core-processing after success will permanently scrap the workpiece
- Core-processing must be executed before unit-assembly steps
- Cannot assume `product-solis` acceptance without verifying all prerequisites

## Output
- `output:form_core`
- `output:treat_core`
- `output:tune_unit`
- `output:activate_joint`
- `output:assemble_unit`
- `output:package_unit`
