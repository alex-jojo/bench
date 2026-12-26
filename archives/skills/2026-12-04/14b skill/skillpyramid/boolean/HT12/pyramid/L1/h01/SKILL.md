---
name: HT-ht12-h01
description: |
  Determine contract hotel for instance H01 using standardized condition evaluation.
---

# Hotel Selection for Instance H01

## Purpose
Select the correct contract hotel for business trip H01 by evaluating conditions a-f in priority order using standardized logic and instance-specific condition-to-hotel mappings.

## When to Use
When processing business trip H01's itinerary and needing to determine the required contract hotel based on predefined condition-to-hotel mappings.

## Inputs / Expected Context
- Boolean values for conditions a-f (early meeting, train travel, 3+ nights, late arrival, first visit, group travel)
- Predefined condition-to-hotel mappings for instance H01: a → Songting Hotel
- Default hotel label (Qinglan Hotel) as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: all conditions evaluated | provides: hotel label based on first true condition]
2. The evaluation follows strict priority order a→b→c→d→e→f, using instance-specific mappings for condition-to-hotel assignments.

## Verification
Confirm that the standardized evaluation logic correctly identifies condition a (meeting at 08:20) as true and maps it to Songting Hotel. Validate that the fallback default is used only when all conditions are false.

## Constraints / Guardrails
- Only applies to business trip H01 with specific condition-to-hotel mappings
- Assumes condition-to-hotel mappings are defined in the input context
- Default hotel (Qinglan) is only used when no conditions are true

## Output
Hotel label "Songting Hotel" when condition a is true, or "Qinglan Hotel" as fallback.
