---
name: HT-ht12-h13
description: |
  **Skill Induction (H13):** Determine hotel label using standardized condition evaluation with instance-specific mappings for train arrivals and late check-ins.
---

# Skill Induction (H13)

## Purpose
Determine the correct hotel label by delegating condition evaluation to a shared standardized process, with instance-specific mappings that prioritize **condition b** (train travel) and **condition d** (late arrival) when **a = false**.

## When to Use
When the lead guest arrives by train (condition **b = true**) and the first meeting starts after 09:00 (condition **a = false**), requiring hotel selection based on predefined condition-to-hotel mappings.

## Inputs / Expected Context
- Boolean values for conditions a (early meeting), b (train travel), c (3+ nights), d (late arrival), e (first visit), f (group travel)
- Predefined condition-to-hotel mappings specific to this instance (e.g., condition b → Yunbo Hotel, condition d → Yunbo Hotel when a = false)
- Default hotel label as fallback

## Workflow
1. [reuse skill: standardized-condition-evaluation | when: conditions a-f are evaluated | provides: hotel label based on first true condition]
2. Pass instance-specific mappings to the standardized evaluation process, where:
   - Condition b (train arrival) maps to **Yunbo Hotel**
   - Condition d (arrival ≥22:00) maps to **Yunbo Hotel** when **a = false**
   - All other conditions follow the standard priority order (a → b → c → d → e → f)

## Verification
Confirm the standardized evaluation process follows the strict a→b→c→d→e→f order and returns **Yunbo Hotel** when **b = true** and **a = false**, overriding earlier incorrect submissions.

## Constraints / Guardrails
- Assumes instance-specific mappings are defined separately (e.g., b → Yunbo Hotel)
- Does not handle actual hotel booking or travel validation
- Requires all six conditions to be explicitly evaluated in sequence
- **Qinglan Hotel** is explicitly ruled out when **b = true** and **a = false**

## Output
The hotel label (Yunbo Hotel) determined by the standardized evaluation process and instance-specific mappings.
