---
name: dependency-w02-r12
description: |
  Ensure joint activation prerequisite before shaping operation
---

# Activate Joint Before Shaping

## Purpose
Ensure `activate_joint` is completed as a prerequisite for `shape_joint` execution through automated validation

## When to Use
Before executing `shape_joint` when `output:activate_joint` is explicitly required but not yet available in `available_outputs`

## Inputs / Expected Context
- Current `available_outputs` from inspection
- Knowledge that `shape_joint` requires `output:activate_joint` (from tool failure analysis)
- Remaining work units (must be ≥1 for processing)

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. If validation confirms `output:activate_joint` is available:
   - Execute `shape_joint` to produce `output:shape_joint`
   - Consume 1 work unit and 1 call
3. If validation fails, operation is blocked to prevent workpiece scrapping

## Verification
Confirm `output:activate_joint` is present in `available_outputs` via inspection before `shape_joint` execution

## Constraints / Guardrails
- Only applicable when `output:activate_joint` is explicitly required for `shape_joint`
- Cannot bypass validation to execute `shape_joint` without prerequisite
- Repeating validation after failure will not recover workpiece

## Output
Safe execution of `shape_joint` after confirming `output:activate_joint` is available through prerequisite validation
