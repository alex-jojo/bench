---
name: mx-mx02-h09
description: |
  Evaluates email priority using shared executive/deadline logic with fallback condition checks
---

# Email Priority Evaluation (H09)

## Purpose
Determines email priority by reusing shared executive sender (e) and deadline (d) logic, while preserving task-specific priority mappings for fallback conditions.

## When to Use
- Emails with potential priority conflicts
- When executive sender (e) or deadline (d) factors are present
- For cases where default priority (P3) might override other conditions

## Inputs / Expected Context
- Email content with potential priority indicators
- Sender's executive status (e)
- Presence of deadline (d)
- Other conditions (a, b, c, f) as needed

## Workflow
1. [reuse skill: priority-determinant-e-d | when: e or d present | provides: executive/deadline priority]
2. If priority determined by e/d → use result
3. Else evaluate remaining conditions:
   - (a AND b) → P0
   - c → P2
   - f → P1
   - Default → P3

## Verification
- Confirm priority aligns with executive/deadline logic first
- Validate fallback conditions (a, b, c, f) when e/d are absent
- Ensure P3 default only applies when no conditions are met

## Constraints / Guardrails
- Prioritizes executive/deadline logic over other conditions
- Maintains original P0/P1/P2/P3 mappings for non-e/d cases
- Preserves original condition precedence when e/d are not present

## Output
- Priority level (P0, P1, P2, or P3) based on shared executive/deadline logic and fallback conditions
