---
name: dependency-w10-r14
description: |
  Calibrate Fixture Prerequisites with Reused Core Formation
---

# Calibrate Fixture Prerequisites

## Purpose
Ensure `calibrate_bench` has required foundational outputs (`output:form_core` and `output:assemble_unit`) before execution, using a shared prerequisite workflow.

## When to Use
When preparing to run `calibrate_bench` in workflows requiring its output, but its prerequisites are unmet. This skill ensures foundational outputs are available through reuse.

## Inputs / Expected Context
- Starting stock must not already include `output:form_core` or `output:assemble_unit`
- No prior processing of these outputs in the current work order

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: prerequisite for calibrate_bench | provides: form_core and assemble_unit]
2. Attempt `calibrate_bench` operation (requires successful completion of step 1)

## Verification
- Confirm `output:form_core` and `output:assemble_unit` are present via the reused skill
- Ensure `calibrate_bench` has valid inputs available before execution
- Verify no work-unit exhaustion or irreversible failures occurred during prerequisite processing

## Constraints / Guardrails
- Core prerequisites must be fulfilled via reuse before calibrate_bench
- Cannot skip prerequisite verification
- Only applicable when calibrate_bench requires unmet foundational outputs

## Output
- `output:form_core` (via reuse)
- `output:assemble_unit` (via reuse)
- Validated readiness to execute `calibrate_bench` with prerequisites met
