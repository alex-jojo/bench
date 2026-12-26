---
name: mx-mx01-h06
description: |
  Delegates email priority determination to the standardized condition-evaluation-priority skill for consistent policy enforcement
---

## Purpose
Serves as a policy-compliant wrapper for email priority assessment by delegating condition evaluation to the standardized condition-evaluation-priority skill.

## When to Use
- When requiring policy-compliant priority determination
- When needing to enforce strict condition evaluation order

## Inputs / Expected Context
- Email content with facts: service failure (a), business impact (b), no workaround (c), deadline (d), executive sender (e), urgent request (f)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: email priority assessment | provides: ordered condition evaluation]
2. Return the priority level (P0-P3) from the referenced skill's output

## Verification
- Confirm priority level matches the condition-evaluation-priority skill's output
- Ensure no additional condition evaluation occurs outside the referenced skill's logic

## Constraints / Guardrails
- Must use the condition-evaluation-priority skill for all condition assessment
- Cannot modify or bypass any evaluation order defined in the referenced skill
- Default (P3) only applies if all conditions are false per the referenced skill's logic

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
