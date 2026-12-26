---
name: HT-ht02-h01
description: |
  Maps **Qinglan Hotel** to condition **a** (early meeting after check-in) via core evaluation logic
---

# Select Qinglan Hotel for Early Meeting Condition

## Purpose
Trigger hotel selection for the case where condition **a** (meeting starts before 09:00 on the day after check-in) is true, using the core sequential evaluation framework.

## When to Use
When condition **a** is explicitly true (meeting starts before 09:00 on the day after check-in), and no prior conditions (a-f) have been evaluated.

## Inputs / Expected Context
- Boolean status of condition **a** (meeting time check)
- Predefined hotel mapping for condition **a** (Qinglan Hotel)
- Access to core condition evaluation framework

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition a is true | provides: name of first true condition]
2. If the core evaluation logic returns **a** as the first true condition, select **Qinglan Hotel** as the result.

## Verification
Confirm that the core evaluation framework was triggered with condition **a** as true, and that **Qinglan Hotel** was selected based on the condition mapping.

## Constraints / Guardrails
- Only applicable when condition **a** is explicitly true
- Must not override other condition mappings defined in higher-level logic
- Assumes predefined hotel mapping for condition **a** is correctly configured

## Output
**Qinglan Hotel** when condition **a** is true, following core evaluation protocol
