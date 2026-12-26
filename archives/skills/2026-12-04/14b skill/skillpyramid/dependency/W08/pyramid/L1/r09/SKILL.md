---
name: dependency-w08-r09
description: |
  Provisional Skill: **Product Delivery Workflow with Conditional Processing**
---

### Provisional Skill: **Product Delivery Workflow with Conditional Processing**

**Supported Rules:**  
- When starting stock includes `output:activate_joint` and `output:treat_core`, but lacks `output:form_core`, `output:shape_joint`, `output:assemble_unit`, [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench], `output:tune_unit`, and `output:package_unit`, these six steps must be completed in some order to satisfy delivery requirements.  
- The observed sequence (`form_core → shape_joint → assemble_unit → [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] → tune_unit → package_unit`) is one valid path, but the evidence does not confirm it is the only valid order. Independent operations (e.g., [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] and `tune_unit`) may be reordered if dependencies are met.  

**Applicability:**  
- This workflow applies to product delivery targets requiring all six outputs. Starting stock must be checked for pre-existing outputs to avoid redundant processing.  

**Unresolved Cases:**  
- Untested possibilities: Whether alternative sequences (e.g., [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] before `assemble_unit`) would also succeed.  
- Evidence rules out: Skipping any of the six steps (`form_core`, `shape_joint`, etc.) or delivering without them, as the terminal success only occurred after all were completed.  

**Observations from Trajectory R09:**  
- All six steps were executed in the observed order, with each producing required outputs.  
- `deliver` succeeded only after all six outputs were available, confirming their necessity.  
- Starting stock precluded reprocessing `activate_joint` and `treat_core`.  

**Preserved Alternatives:**  
- Reordering of independent steps (e.g., [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] and `tune_unit`) remains plausible.  
- No evidence confirms whether partial reordering (e.g., `tune_unit` before `assemble_unit`) would fail or succeed.

## Purpose
Execute a conditional processing workflow to produce all required outputs for product delivery, leveraging the `calibrate-bench` skill as a prerequisite for dependent operations.

## When to Use
When the workpiece requires all six outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) for delivery and starting stock lacks any of them.

## Inputs / Expected Context
- Starting stock must include `output:activate_joint` and `output:treat_core`.
- Workpiece must have sufficient work units to complete all six steps.
- No prior outputs for `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, or `package_unit`.

## Workflow
1. [reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench]
2. Execute `form_core` to produce `output:form_core`.
3. Execute `shape_joint` to produce `output:shape_joint`.
4. Execute `assemble_unit` to produce `output:assemble_unit`.
5. Execute `tune_unit` to produce `output:tune_unit`.
6. Execute `package_unit` to produce `output:package_unit`.
7. Confirm all six outputs are available via `inspect`.

## Verification
- The `inspect` tool confirms all six outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present in `available_outputs`.
- No errors or missing prerequisites are reported during processing.
- `deliver` succeeds only after all six outputs are available.

## Constraints / Guardrails
- Repeating `calibrate_bench` after completion will scrap the workpiece.
- Calibration must be completed before `tune_unit` and `package_unit`.
- Independent steps ([reuse skill: calibrate-bench | when: prerequisite | provides: output:calibrate_bench] and `tune_unit`) may be reordered if dependencies are met.

## Output
- All six required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) for product delivery.
