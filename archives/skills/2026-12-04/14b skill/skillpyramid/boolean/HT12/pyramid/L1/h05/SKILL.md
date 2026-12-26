---
name: HT-ht12-h05
description: |
  **Hotel Selection for Solo First-Time Traveler**
---

**Hotel Selection for Solo First-Time Traveler**  
When the lead guest travels alone (f = false), has visited the city before (e = false), and arrives by flight (b = false), the default hotel is selected. This scenario triggered the default due to falsified conditions a (early meeting), c (3+ nights), and b (train travel). The incorrect submission of "Hechuan Hotel" confirms the default must be one of the remaining three options. The evaluation now delegates to the shared logic for consistent decision-making.

**Unresolved Alternative**: The exact condition-to-hotel mapping remains undefined, but the shared evaluation process ensures the default is applied when all conditions are false.

[reuse skill: standardized-condition-evaluation | when: all six conditions a-f are false | provides: default hotel selection]

# Hotel Selection for Solo First-Time Traveler

## Purpose
Determine the contract hotel for a solo traveler who has visited the destination before and arrives by flight, using the shared evaluation logic.

## When to Use
When the lead guest is traveling alone, has prior visit history, and arrives via flight, with all six conditions (a-f) being false.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Predefined condition-to-hotel mappings (specific to this instance)
- Default hotel label as fallback

## Workflow
1. Delegate to the shared standardized condition evaluation logic to check all six conditions (a-f) in sequence.
2. Since this scenario has e = false (not first visit) and f = false (solo traveler), the evaluation will proceed through all conditions and apply the default hotel.

## Verification
Confirm that the standardized condition evaluation logic is correctly invoked and that the default hotel is selected when all six conditions are false.

## Constraints / Guardrails
- This skill assumes the standardized condition evaluation logic is correctly configured with the instance-specific condition-to-hotel mappings.
- Does not handle actual hotel booking or validation of travel details.
- Requires all six conditions to be explicitly evaluated in sequence via the shared logic.

## Output
The default hotel label (Songting, Yunbo, Hechuan, or Qinglan) determined by the shared evaluation process when all six conditions are false.
