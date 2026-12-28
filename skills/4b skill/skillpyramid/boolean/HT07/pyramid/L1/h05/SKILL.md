---
name: HT-ht07-h05
description: |
  **Skill:**
---

**Skill:**  
Delegates hotel selection to the shared condition-evaluation skill, which determines the contract hotel based on the first true condition (a, b, c, d, e, f) in order, with a specific rule for condition a.

# HT-ht07-h05

## Purpose
Selects the contract hotel by delegating to the shared condition-evaluation skill, which evaluates conditions a-f in sequence and applies the Songting Hotel rule for condition a.

## When to Use
When determining the contract hotel based on the first true condition among a, b, c, d, e, f, with a specific rule for condition a.

## Inputs / Expected Context
- Conditions a, b, c, d, e, f: Evaluated in order to determine the contract hotel
- Default hotel: "Qinglan Hotel" if all conditions are false

## Workflow
1. [reuse skill: hotel-selection-condition-evaluation | when: conditions a-f are evaluated in order | provides: contract hotel based on first true condition]

## Verification
- Confirm conditions a-f are evaluated in order
- Ensure the hotel selection matches the first true condition or default
- Validate the reuse reference to the shared skill is correctly implemented

## Constraints / Guardrails
- Only applicable when the shared condition-evaluation skill is used
- Preserves original condition evaluation order
- Does not conflict with other condition-based hotel selections

## Output
"Songting Hotel" if condition a is true, or the first true condition's hotel, or "Qinglan Hotel" if all conditions are false
