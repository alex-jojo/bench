---
name: HT-ht03-h10
description: |
  Selects Songting Hotel when the lead guest's first visit (e = true) and train arrival (b = true) conditions are met through the shared condition evaluation workflow
---

# HT-ht03-h10 - Songting Hotel Selection

## Purpose
Selects Songting Hotel when the lead guest's first visit (e = true) and train arrival (b = true) conditions are met, using the standardized condition evaluation workflow.

## When to Use
- When the lead guest is visiting the city for the first time (e = true)
- When the lead guest arrives by train (b = true)
- When the shared condition evaluation workflow identifies e as the first true condition

## Inputs / Expected Context
- Scheduled check-in date and time
- Lead guest's intercity travel method (b condition)
- First visit status (e condition)
- Other conditions (a, c, d, f) as evaluated by the shared workflow

## Workflow
1. [reuse skill: condition-evaluation-workflow | when: e = true and b = true | provides: priority-based hotel selection]
2. If the shared workflow identifies e as the first true condition:
   - Select **Songting Hotel** as the contract hotel
3. If e is not the first true condition, defer to the shared workflow's default behavior

## Verification
- Confirm Songting Hotel is selected when e = true and b = true
- Ensure the shared workflow's priority order (a → c → d → e → f) is preserved
- Validate that e = true and b = true are treated as strong indicators for Songting Hotel

## Constraints / Guardrails
- Only applies when e = true and b = true
- Cannot override the shared workflow's priority order
- Requires the shared workflow to have e mapped to Songting Hotel
- Must be used in conjunction with the condition-evaluation-workflow skill
