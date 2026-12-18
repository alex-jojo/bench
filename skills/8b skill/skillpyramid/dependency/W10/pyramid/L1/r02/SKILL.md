---
name: direct-core-formation
description: |
  Forms a core by reusing the execute-tool-directly skill to execute the form_core tool when treated_core is pre-present in starting_stock.
---

## Purpose
Forms a core by reusing the execute-tool-directly skill to execute the form_core tool when treated_core is pre-present in starting_stock.

## When to Use
When treated_core is confirmed to be present in starting_stock and no intermediate steps are required for core formation.

## Inputs / Expected Context
- treated_core must be present in starting_stock
- The target output is the formed_core produced by form_core

## Workflow
1. [reuse skill: execute-tool-directly | when: treated_core is in starting_stock | provides: formed core]
2. Verify formed_core appears in available_outputs after execution
3. Confirm no additional prerequisites or steps are needed for this specific target

## Verification
Check that formed_core is listed in available_outputs after executing form_core via the reuse relationship.

## Constraints / Guardrails
- Requires treated_core to be explicitly present in starting_stock
- Cannot be used if form_core requires additional steps beyond starting_stock
- Avoids unnecessary operations like calibrate_bench or shape_joint that are irrelevant to this specific target

## Output
The formed_core output produced by executing form_core when treated_core is available in starting_stock.
