---
name: HT-ht09-h11
description: |
  **Skill:** Select Songting Hotel if condition a is true, defaulting to Qinglan Hotel otherwise
---

# Evaluate Condition a for Hotel Selection

## Purpose
Determine if condition **a** (early morning meeting) applies to select **Songting Hotel**, otherwise fall back to the default hotel using shared evaluation logic.

## When to Use
When assessing hotel selection for a business trip where the first meeting after check-in starts strictly before 09:00 local time.

## Inputs / Expected Context
- Business trip itinerary with evaluated conditions (a-f)
- [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection]
- Predefined hotel mappings for this skill: a → Songting Hotel, default → Qinglan Hotel

## Workflow
1. [reuse skill: evaluate-conditions-select-hotel | when: condition evaluation | provides: hotel selection]
   a. With condition mappings: a → Songting Hotel
   b. Default hotel: Qinglan Hotel
2. The shared skill will evaluate conditions in order (a → b → c → d → e → f)
3. If condition **a** is true, **Songting Hotel** is selected immediately
4. If **a** is false, other conditions (b-f) are evaluated by other skills

## Verification
- Confirm condition **a** was checked first
- Validate **Songting Hotel** is selected when **a** is true
- Ensure **Qinglan Hotel** is selected as fallback when **a** is false

## Constraints / Guardrails
- Only maps condition **a** to **Songting Hotel**
- Default hotel is **Qinglan Hotel** when no conditions apply
- Does not handle condition mappings for b-f (see other skills)

## Output
**Songting Hotel** if condition **a** is true, otherwise **Qinglan Hotel** (or hotel determined by other skills for conditions b-f)
