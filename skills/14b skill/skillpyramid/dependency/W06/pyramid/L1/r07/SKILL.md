---
name: dependency-w06-r07
description: |
  Provisional Skill: Tuning-Station Output Production with Form Core Reuse
---

### Provisional Skill: Tuning-Station Output Production with Form Core Reuse

**Established Rules from Observations:**  
- The target `output:tune_unit` requires completing **shape_joint**, **assemble_unit**, **calibrate_bench**, and **tune_unit** in sequence, building on the pre-existing `output:activate_joint`, `output:form_core`, and `output:treat_core` in starting stock.  
- All intermediate steps (`shape_joint`, `assemble_unit`, `calibrate_bench`) are independent of one another but must precede `tune_unit` to satisfy its implicit input dependencies (inferred from successful execution order).  
- Submission via `finish_work_order` is valid once `output:tune_unit` is available.  

**Untested Possibilities:**  
- Whether `calibrate_bench` could be skipped if its output is not strictly required by downstream steps (not ruled out by this trajectory).  
- Whether reordering steps (e.g., `calibrate_bench` before `shape_joint`) would still succeed (not tested here).  

**Unruled-Out Cases:**  
- The necessity of `assemble_unit` and `calibrate_bench` for `tune_unit` is confirmed here, but their role in broader workflows remains untested.  
- Alternative paths leveraging pre-existing stock (e.g., skipping steps with redundant outputs) are not invalidated by this data.  

**Preserved Explanations:**  
- The sequence reflects a valid path for this instance but does not generalize to all cases (e.g., input dependencies may vary in other scenarios).  
- The success of this trajectory does not confirm that other sequences are invalid, only that this one works under the observed conditions.

## Purpose
Produce `output:tune_unit` by executing dependent operations while reusing the shared `form_core` capability when required.

## When to Use
When the target requires `output:tune_unit` and either `output:form_core` is missing from starting_stock or needs explicit generation.

## Inputs / Expected Context
- Starting stock with `output:activate_joint` and `output:treat_core`  
- `output:form_core` may be present or generated via [reuse skill: form-core-output | when: output:form_core not present | provides: output:form_core]  
- Sufficient work units (1 unit consumed by `form_core` if required)

## Workflow
1. [reuse skill: form-core-output | when: output:form_core not present | provides: output:form_core]  
2. Execute `shape_joint` at the joint-shaping station.  
3. Execute `assemble_unit` at the assembly station.  
4. Execute `calibrate_bench` to produce its calibrated fixture output.  
5. Execute `tune_unit` at the tuning station to produce `output:tune_unit`.  
6. Confirm via inspection that `output:tune_unit` is available.

## Verification
Check `available_outputs` after processing to confirm `output:tune_unit` is present and `output:form_core` was successfully generated if required.

## Constraints / Guardrails
- If `form_core` is repeated after completion, it will scrap the workpiece.  
- `tune_unit` must follow `shape_joint`, `assemble_unit`, and `calibrate_bench` in execution order.  
- `output:form_core` must be available before proceeding to `shape_joint`.

## Output
`output:tune_unit` produced by the tuning station, with `output:form_core` generated as needed via reuse reference.
