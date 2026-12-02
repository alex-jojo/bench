---
name: ht-ht06-h16
description: |
  Selects hotel for trips with specific condition facts using condition-evaluation
---

# Hotel Selection for Observation H16

## Purpose
Selects the appropriate hotel based on trip-specific conditions using a shared condition evaluation framework.

## When to Use
When evaluating hotel options for a trip where the lead guest travels alone (f=false), has visited before (e=false), arrives via flight (b=false), stays three nights (c=true), arrives at 22:30 (d=true), and has a meeting at 08:30 (a=true).

## Inputs / Expected Context
- Condition facts: a=true, b=false, c=true, d=true, e=false, f=false
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel

## Workflow
1. [reuse skill: condition-evaluation | when: conditions a-f are evaluated | provides: hotel based on first true condition]

## Verification
Confirm the selected hotel matches the output of the condition-evaluation skill for the given condition facts.

## Constraints / Guardrails
- Conditions must follow the strict evaluation order defined in condition-evaluation.
- The first true condition overrides all subsequent conditions.
- The default hotel is only used if all conditions are false.

## Output
The hotel selected based on the shared condition evaluation framework for the specific observation.
