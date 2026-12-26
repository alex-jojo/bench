---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock composition before processing. Follow enforced sequence: treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit. Inspect available_outputs after each tool and before submission. Use `deliver` only when all required outputs are confirmed. Always check prerequisites against available_outputs and episode_completed_operations. Avoid non-essential operations that consume work units without advancing toward the target. For example: `form_core` must complete before `assemble_unit` can succeed. Use `inspect` after major operations to validate progress and ensure all required inputs are met.


## New Section

## Critical workflow steps
1. **Confirm starting stock**: Verify output:treat_core is present. Check for output:activate_joint, output:form_core, and other pre-existing outputs.
2. **Strict sequence**: Execute treat_core → form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit in order. No skips or reorders allowed.
3. **Inspection requirement**: Use `inspect` after each tool to confirm outputs. Only call `deliver` when all acceptance rules are met and output:tune_unit is available.
4. **Failure penalty**: Skipping starting_stock checks or altering sequences results in workflow failure. Success reward: Complete all steps with inspection verification.