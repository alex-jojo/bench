---
name: packaging-station-prerequisite-dependency
description: |
  Delegates prerequisite validation for package_unit to shared validation pattern
---

# Packaging-Station Prerequisite Dependency

## Purpose
Delegate verification of all required dependencies for package_unit to the shared prerequisite-validation-for-processing-steps skill

## When to Use
Before invoking `package_unit` when unmet prerequisites are suspected based on prior operation failures

## Inputs / Expected Context
- Target processing step: `package_unit`
- Required inputs for `package_unit`: `calibrate_bench`, `tune_unit`, `form_core`, `treat_core`, `activate_joint`, `shape_joint`, `assemble_unit`
- Available outputs list
- Starting_stock contents
- Episode-completed operations history

## Workflow
[reuse skill: prerequisite-validation-for-processing-steps | when: validating package_unit prerequisites | provides: dependency confirmation]
1. Trigger shared prerequisite validation for `package_unit` with its required inputs
2. Confirm validation result indicates all dependencies are satisfied

## Verification
Check that shared validation confirms availability of: `treat_core`, `form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`, `tune_unit`, and `assemble_unit` in starting_stock or available_outputs

## Constraints / Guardrails
- `package_unit` cannot be executed without all prerequisite outputs
- Order matters: `assemble_unit` may need to be completed before packaging
- `form_core` requires integration with `treat_core` for completeness
- `tune_unit` is a critical but often untested prerequisite

## Output
Ready state for `package_unit` execution with all dependencies validated and available in starting_stock
