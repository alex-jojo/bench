---
name: dependency-w06-r15
description: |
  Calibrate Bench Prerequisites with Form Core Delegation
---

# Calibrate Bench Prerequisites with Form Core Delegation

## Purpose
Identify missing prerequisites for `calibrate_bench` while delegating core formation to a reusable atomic operation.

## When to Use
When attempting `calibrate_bench` after `treat_core` and `activate_joint` fails due to missing `output:form_core`.

## Inputs / Expected Context
- Completed `treat_core` and `activate_joint` operations
- Missing `output:form_core` in available outputs
- Sufficient work units (1 unit consumed by delegated form_core)

## Workflow
1. [reuse skill: form-core-output | when: output:form_core needed | provides: formed core output]
2. Execute `calibrate_bench` after confirming `output:form_core` availability
3. Verify calibration prerequisites are now satisfied

## Verification
Check `available_outputs` for both `output:form_core` (via reuse) and `output:calibrate_bench` post-execution.

## Constraints / Guardrails
- Do not manually execute `form_core` - use delegated reuse reference
- Calibration failure may still occur if other prerequisites remain unmet
- Single-use operation: Repeating calibration after failure scraps workpiece

## Output
Diagnostic confirmation of prerequisite status with `output:form_core` availability
