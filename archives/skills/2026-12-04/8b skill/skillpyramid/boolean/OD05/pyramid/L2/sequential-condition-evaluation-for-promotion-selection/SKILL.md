---
name: sequential-condition-evaluation-for-promotion-selection
description: |
  Abstract pattern for selecting promotions through sequential condition evaluation using all six facts exactly once across three conditions.
---

# Sequential Condition Evaluation for Promotion Selection

## Purpose
Determine the applicable promotion by sequentially evaluating three conditions that collectively use all six facts (a, b, c, d, e, f) exactly once. The first true condition triggers its associated promotion; if all are false, apply the default.

## When to Use
- Promotions depend on condition order
- Conditions must use all six facts exactly once
- Three distinct conditions with unique fact combinations

## Inputs / Expected Context
- Three conditions structured as fact combinations (AND/OR)
- Six facts (a, b, c, d, e, f) used exactly once across conditions
- Four possible promotions: "Double points", "CNY 20 off", "Free shipping", "No promotion"

## Workflow
1. Evaluate first condition: Check if it contains any true facts
2. If true, apply its associated promotion and terminate
3. If false, evaluate second condition
4. If true, apply its promotion and terminate
5. If false, evaluate third condition
6. If true, apply its promotion and terminate
7. If all false, apply "No promotion" as default

## Verification
- Confirm conditions use all six facts exactly once
- Validate promotion matches first true condition
- Ensure default applies only when all conditions are false

## Constraints / Guardrails
- Conditions must be mutually exclusive in fact usage
- Promotion mapping must be explicitly defined per condition
- Condition order determines outcome; cannot be reordered
- No fact can appear in more than one condition

## Output
- One of four promotions: "Double points", "CNY 20 off", "Free shipping", or "No promotion"
