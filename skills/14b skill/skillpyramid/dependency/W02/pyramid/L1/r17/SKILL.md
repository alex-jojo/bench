---
name: dependency-w02-r17
description: |
  Packaging-Station Output Dependency with Prerequisite Validation
---

# Packaging-Station Output Dependency

## Purpose
Ensure `package_unit` execution only occurs after validating all required prerequisites through a dedicated validation step.

## When to Use
Before executing `package_unit` when there is uncertainty about whether all required inputs (e.g., `tune_unit`) have been completed.

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Knowledge of `package_unit`'s implicit prerequisite dependencies (e.g., `tune_unit`)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. If validation confirms all required inputs are present, proceed with `package_unit` execution
3. If validation fails, do not execute `package_unit` to avoid scrapping the workpiece

## Verification
Confirm that `validate-prerequisites` has been executed and confirmed all required inputs (including `tune_unit`) are present in `available_outputs` before attempting `package_unit`.

## Constraints / Guardrails
- Cannot be used independently of `validate-prerequisites`
- Must be executed before `package_unit` to prevent irreversible failure
- Does not address untested possibilities beyond explicitly named prerequisites

## Output
Safe execution of `package_unit` after prerequisite validation, or explicit failure prevention if dependencies are unmet
