---
name: HT-ht02-h09
description: |
  Maps condition **a** (early morning meeting) to **Hechuan Hotel** via shared evaluation logic
---

# HT-ht02-h09: Condition-a-to-Hechuan-Hotel Mapping

## Purpose
Provide the hotel selection rule for condition **a** (meeting starts strictly before 09:00 on the morning after check-in) by delegating to the shared condition evaluation framework.

## When to Use
When condition **a** is true (meeting starts before 09:00 on the morning after check-in) and no higher-priority condition (a → b → c → d → e → f) has already been satisfied.

## Inputs / Expected Context
- Boolean status of condition **a**
- Reuse reference to `core-condition-evaluation-logic`

## Workflow
1. [reuse skill: core-condition-evaluation-logic | when: condition evaluation needed | provides: first true condition in a→b→c→d→e→f sequence]
2. If condition **a** is true, the shared evaluation logic will select **Hechuan Hotel** as required by this skill's mapping.

## Verification
Confirm that the shared evaluation logic was invoked and that **Hechuan Hotel** was selected when condition **a** was true and no higher-priority condition was satisfied.

## Constraints / Guardrails
- This skill only defines the hotel mapping for condition **a**; the actual evaluation sequence is handled by the shared skill.
- Higher-priority conditions (b, c, d, e, f) take precedence over this rule.

## Output
**Hechuan Hotel** when condition **a** is true and no higher-priority condition is satisfied.
