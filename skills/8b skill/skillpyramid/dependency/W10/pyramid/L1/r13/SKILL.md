---
name: dependency-w10-r13
description: |
  Assembly-Station Prerequisite Dependency with Direct Tool Execution
---

## Purpose
Executes core-forming, joint-shaping, and core-treatment tools directly when prerequisites are met in starting_stock, generating required outputs for assembly operations.

## When to Use
When assembling units requires direct tool execution for core treatment, joint shaping, or core formation, and prerequisites are confirmed in starting_stock.

## Inputs / Expected Context
- Starting_stock must contain `form_core`, `shape_joint`, and `treat_core` prerequisites.
- Available_outputs must include `output:activate_joint`, `output:shape_joint`, and `output:treat_core` from prior tool executions.

## Workflow
1. [reuse skill: execute-tool-directly | when: form_core in starting_stock | provides: formed core] to produce `output:form_core`
2. [reuse skill: execute-tool-directly | when: shape_joint in starting_stock | provides: shaped joint] to produce `output:shape_joint`
3. [reuse skill: execute-tool-directly | when: treat_core in starting_stock | provides: treated core] to produce `output:treat_core`
4. Attempt `assemble_unit` with outputs from steps 1-3. If prerequisites are missing, repeat with additional tool executions.

## Verification
Confirm `output:form_core`, `output:shape_joint`, and `output:treat_core` appear in available_outputs after tool executions. Check that `assemble_unit` fails with `missing_processing_prerequisite` if incomplete.

## Constraints / Guardrails
- Requires all core-forming, joint-shaping, and core-treatment prerequisites to be in starting_stock.
- Cannot execute if prerequisite outputs are missing from starting_stock or available_outputs.
- Assembly failure with `missing_processing_prerequisite` indicates need for additional tool executions.

## Output
`output:form_core`, `output:shape_joint`, `output:treat_core` from direct tool executions, and `assemble_unit` attempt status.
