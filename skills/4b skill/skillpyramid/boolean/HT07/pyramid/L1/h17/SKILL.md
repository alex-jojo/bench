---
name: HT-ht07-h17
description: |
  **Skill:** Selects Hechuan Hotel when condition a is true, but delegates the core condition evaluation logic to the shared hotel selection skill.
---

# HT-ht07-h17 - Hechuan Hotel Rule

## Purpose
Selects Hechuan Hotel when condition a is true, but delegates the core condition evaluation logic to the shared hotel selection skill.

## When to Use
When condition a (meeting time < 09:00) is true and no higher-priority conditions override this rule. Otherwise, follows original logic.

## Inputs / Expected Context
- Condition a: Meeting time < 09:00 on day after check-in
- Other conditions (b, c, d, e, f) are evaluated in order but not overriding this rule

## Workflow
1. Check if condition a is true (meeting time < 09:00)
2. [reuse skill: hotel-selection-condition-evaluation | when: condition a is true | provides: Hotel selection based on conditions a-f]
3. If the reused skill returns a hotel, select it
4. If the reused skill returns false, defer to subsequent conditions or default (Hechuan Hotel as original logic)

## Verification
- Confirm meeting time is strictly before 09:00
- Ensure no higher-priority conditions (b, c, d, e, f) are true
- Validate hotel selection matches the first true condition (Songting Hotel via reuse or Hechuan Hotel via original logic)

## Constraints / Guardrails
- Only applicable when condition a is true and not overridden by other conditions
- Preserves original condition evaluation order
- Does not conflict with other condition-based hotel selections
- Ensures shared hotel selection logic is used when condition a is true

## Output
"Songting Hotel" (via reuse) or "Hechuan Hotel" (via original logic)
