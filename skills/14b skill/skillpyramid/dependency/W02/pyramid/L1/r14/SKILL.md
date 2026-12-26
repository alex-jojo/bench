---
name: dependency-w02-r14
description: |
  Assembly-Station Output Production with Prerequisite Validation
---

# Assembly-Station Output Production with Prerequisite Validation

## Purpose
Produce `output:assemble_unit` by ensuring all required prerequisites are validated before execution, preventing irreversible workpiece failure.

## When to Use
When preparing to execute `assemble_unit`, particularly when prior steps like `activate_joint`, `calibrate_bench`, and `form_core` have been completed but the assembly operation still fails due to unmet dependencies.

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Knowledge of required prerequisites for `assemble_unit` (e.g., `activate_joint`, `calibrate_bench`, `form_core`)
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. Attempt `assemble_unit` only after validation confirms all required inputs are present in `available_outputs`
3. If validation fails, terminate without execution to prevent scrapping

## Verification
Confirm prerequisite validation was executed before tool execution. Use `inspect` to verify output availability and ensure validation logic was applied.

## Constraints / Guardrails
- Cannot proceed without successful prerequisite validation
- Must be executed before any tool that depends on prior processing steps
- Repeating validation after a tool has already failed will not recover the workpiece

## Output
Safe execution of `assemble_unit` with confirmed prerequisites, or termination to prevent workpiece scrapping
