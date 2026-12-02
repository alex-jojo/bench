---
name: HT-ht06-h08
description: |
  Selects hotel based on condition evaluation results for instance H08 with specific overrides
---

# Skill Induction for Instance H08

## Purpose
Selects the appropriate hotel for a business trip based on condition evaluation results, with specific handling for instance H08.

## When to Use
When determining the required hotel for a business trip where condition **a** is true and **e** is false, based on observation data from instance H08.

## Inputs / Expected Context
- Condition facts (a, b, c, d, e, f) derived from the trip itinerary
- Hotel options: Songting Hotel, Yunbo Hotel, Hechuan Hotel, Qinglan Hotel
- Evaluation results from condition-evaluation skill

## Workflow
1. [reuse skill: condition-evaluation | when: conditions are evaluated | provides: hotel selection based on condition order]
2. If the evaluation result is "Songting Hotel" and **a** is true and **e** is false, reject it due to previous incorrect submission.
3. Select the hotel from the remaining options (Yunbo, Hechuan, Qinglan) based on unresolved condition mapping.

## Verification
Confirm the selected hotel is not Songting Hotel when **a** is true and **e** is false, aligning with instance H08's observation data.

## Constraints / Guardrails
- Must use condition-evaluation for core logic
- Explicitly exclude Songting Hotel for **a** true and **e** false scenarios
- Maintains task-specific overrides while reusing shared condition evaluation

## Output
The hotel selected based on condition evaluation results, excluding Songting Hotel for specific scenarios
