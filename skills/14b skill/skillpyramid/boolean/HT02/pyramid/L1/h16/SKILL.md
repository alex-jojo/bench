---
name: HT-ht02-h16
description: |
  **Skill for Instance H16** using core condition evaluation logic
---

# Skill for Instance H16

## Purpose
Delegate hotel selection to the core condition-evaluation framework, which determines the correct hotel based on the lead guest's itinerary details and predefined condition-to-hotel mappings.

## When to Use
When processing a business trip itinerary for H16, where condition **a** (meeting before 09:00) is true and triggers **Qinglan Hotel** via the core condition-evaluation logic.

## Inputs / Expected Context
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)
- Predefined hotel mappings for each condition (managed by higher-level skills)

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: hotel selection needed | provides: first true condition name]
2. The core logic evaluates conditions in order (a → b → c → d → e → f) and returns the name of the first true condition.
3. For H16, condition **a** is true (meeting at 08:30), so **Qinglan Hotel** is selected by applying the predefined mapping for condition **a**.

## Verification
Confirm that the core logic was triggered and that the returned condition matches the expected result for H16 (condition **a** is true), and that the hotel mapping for **a** resolves to **Qinglan Hotel**.

## Constraints / Guardrails
- Conditions must be passed accurately to the core logic.
- The hotel mapping for condition **a** must be explicitly defined in higher-level configuration.
- No local overrides are allowed; the core logic must handle all decisions.

## Output
The name of the hotel selected by applying the predefined mapping to the first true condition returned by the core logic (Qinglan Hotel for H16 when **a** is true).
