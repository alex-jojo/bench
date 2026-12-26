---
name: dependency-w10-r07
description: |
  Provisional Skill: Tuning-Station Output Production with Prerequisite Delegation
---

### Provisional Skill: Tuning-Station Output Production with Prerequisite Delegation

**Established Rules from Observations:**  
- To produce `output:tune_unit`, the sequence **[reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly required | provides: output:form_core, output:assemble_unit] → activate_joint → shape_joint → calibrate_bench → tune_unit** was executed successfully.  
- Inspection confirmed all intermediate outputs (`output:activate_joint`, `output:shape_joint`, `output:calibrate_bench`) were available before `tune_unit` was processed.  
- The prerequisite core/assembly outputs are now delegated to a shared atomic skill rather than being directly implemented here.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Untested:** Whether steps like `calibrate_bench` or `activate_joint` could be omitted or reordered (e.g., calibrating the bench before shaping the joint).  
- **Ruled Out:** The need to repeat any step (e.g., reactivating the joint) or using unmentioned dependencies (e.g., `output:package_unit`) for `tune_unit` acceptance.  

**Limitations:**  
This single example does not confirm that the observed sequence is universally required. Alternative paths (e.g., skipping `calibrate_bench` if the bench was already calibrated) remain plausible but unverified.

## Purpose
Produce `output:tune_unit` by reusing foundational core/assembly prerequisites and executing tuning-specific steps.

## When to Use
When `output:tune_unit` is required and foundational `output:form_core`/`output:assemble_unit` are prerequisites but not already available.

## Inputs / Expected Context
- Starting stock must not include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: foundational core/assembly required | provides: output:form_core, output:assemble_unit]
2. Run `activate_joint` tool to produce `output:activate_joint`
3. Run `shape_joint` tool to produce `output:shape_joint`
4. Run `calibrate_bench` tool to produce `output:calibrate_bench`
5. Run `tune_unit` tool to produce `output:tune_unit`

## Verification
- Confirm `output:tune_unit` is present in `available_outputs` after execution
- Ensure all prerequisite outputs (`output:form_core`, `output:assemble_unit`, etc.) were successfully generated
- Validate no work-unit exhaustion or irreversible failures occurred

## Constraints / Guardrails
- Must follow exact sequence: core/assembly prerequisites → joint activation → joint shaping → bench calibration → tuning
- Cannot skip or reorder steps without verification
- Only applicable when `output:tune_unit` is explicitly required

## Output
- `output:tune_unit` (tuning-station output)
