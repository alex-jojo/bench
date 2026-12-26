---
name: HT-ht10-abstract-pattern
description: |
  Abstract pattern for condition-based hotel selection using ordered evaluation of six facts (a-f) with a default fallback.
---

# Condition-Based Hotel Selection Framework

## Purpose
Provide a high-level schema for selecting one of four hotels based on ordered evaluation of six conditions (a-f) with a fallback default.

## When to Use
When evaluating business trip itineraries to determine the appropriate contract hotel for a company, following a strict evaluation order of conditions a through f.

## Inputs / Expected Context
- Business trip itinerary with check-in date/time
- Meeting schedule details
- Travel mode (intercity transport type)
- Hotel arrival time
- Destination visit status (first visit)
- Group size (number of travelers)

## Workflow
1. [reuse skill: condition-evaluation-logic | when: evaluating conditions a-f | provides: hotel selection based on first true condition]
2. The condition-evaluation-logic skill handles sequential evaluation of conditions a→b→c→d→e→f and applies the first matching hotel rule.

## Verification
Confirm that the selected hotel matches the first true condition in the ordered sequence, or the default if all conditions are false. Validate against the condition-evaluation-logic skill's implementation.

## Constraints / Guardrails
- Conditions must be evaluated strictly in the defined order (a-f)
- No condition can override a previously evaluated condition
- Default hotel is only used when all conditions are explicitly false
- Condition evaluation is delegated to the condition-evaluation-logic skill
- Lower-level skills define specific condition-to-hotel mappings

## Output
A selected hotel from the set {Hechuan Hotel, Yunbo Hotel, Qinglan Hotel, Songting Hotel} based on the first true condition in the evaluation sequence.
