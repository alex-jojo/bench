---
name: HT-ht12-h16
description: |
  **Skill:**
---

Delegate hotel selection to shared evaluation logic with condition **a** → **Songting Hotel**.

# HT-ht12-h16 Hotel Selection

## Purpose
Select the contract hotel by evaluating conditions a-f in sequence, with a specific mapping of condition **a** to **Songting Hotel**.

## When to Use
When the lead guest's first meeting on the day after check-in starts strictly before 09:00 (condition **a** is true), or when evaluating all conditions in order with fallback to default.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Predefined condition-to-hotel mapping: {a: "Songting Hotel"}
- Default hotel label as fallback
- [reuse skill: standardized-condition-evaluation | when: conditions a-f evaluated | provides: hotel label]

## Workflow
1. Pass the six boolean conditions (a-f) to the shared evaluation logic.
2. Specify the condition-to-hotel mapping {a: "Songting Hotel"}.
3. Let the shared logic evaluate conditions in order and return the selected hotel label.

## Verification
Confirm that the shared evaluation logic is triggered with the correct conditions and mapping. Validate that the output matches **Songting Hotel** when condition **a** is true, and follows fallback rules otherwise.

## Constraints / Guardrails
- Assumes condition **a** is prioritized in the shared evaluation workflow
- Does not handle actual travel data validation
- Depends on accurate boolean evaluation of all six conditions

## Output
Hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the shared evaluation logic based on condition **a** and fallback rules.
