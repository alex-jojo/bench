---
name: HT-ht02-h05
description: |
  Select hotel based on condition a evaluation using core evaluation logic
---

# Hotel Selection for Instance H05

## Purpose
Determine the contract hotel by delegating condition evaluation to core logic, with Qinglan Hotel mapped to condition a through higher-level configuration.

## When to Use
When processing a business trip itinerary where condition a (meeting time) needs to be evaluated as part of the priority sequence.

## Inputs / Expected Context
- Boolean status of conditions a through f (meeting time, intercity transport mode, consecutive nights, arrival time, first visit, group size)
- Hotel mappings for conditions (managed by higher-level skills)

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: evaluating conditions a-f in order | provides: first true condition in sequence a→b→c→d→e→f]
2. Pass condition statuses to the core evaluation logic
3. Map the returned condition to hotel selection (Qinglan Hotel when condition a is true)
4. Return the hotel selected by the condition mapping

## Verification
Confirm that:
- Condition evaluation followed the strict priority order (a → b → c → d → e → f)
- Core evaluation logic was used for condition sequence processing
- Qinglan Hotel was selected when condition a was true
- Hotel mappings were sourced from higher-level configuration rather than local definitions

## Constraints / Guardrails
- Condition evaluation sequence must remain unchanged
- Hotel mappings are externalized to higher-level configuration
- This skill must not contain any hotel-specific mapping logic
- Core evaluation logic must not be modified in this skill

## Output
The name of the hotel corresponding to the first true condition in the evaluation sequence, with Qinglan Hotel selected when condition a is true
