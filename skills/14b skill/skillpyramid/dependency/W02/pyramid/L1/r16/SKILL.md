---
name: dependency-w02-r16
description: |
  Prerequisite Validation for Tuning-Station Output (with shared validation)
---

# Prerequisite Validation for Tuning-Station Output

## Purpose
Ensure all untested prerequisites for `tune_unit` are validated before execution using shared validation logic

## When to Use
Before executing `tune_unit` when untested prerequisites exist (e.g., missing `assemble_unit`, `package_unit`, or other unobserved dependencies)

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Knowledge of `tune_unit`'s untested prerequisites (from failure analysis)
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. If validation confirms all prerequisites are met:
   - Proceed with `tune_unit` execution
   - Consume 1 work unit and 1 call
3. If validation fails:
   - Fail operation with "missing_processing_prerequisite" error
   - Prevent tool execution to avoid workpiece scrapping

## Verification
Confirm validation step successfully identifies required inputs for `tune_unit` before execution. Use `inspect` to verify output availability post-validation.

## Constraints / Guardrails
- Must be used before any `tune_unit` execution attempt
- Cannot override known missing prerequisites identified by validate-prerequisites
- Repeating validation after failure will not recover workpiece

## Output
Confirmation that all `tune_unit` prerequisites are validated via shared validation logic, enabling safe execution
