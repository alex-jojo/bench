---
name: MX-mx03-h13
description: |
  Provisional Skill for Priority Labeling
---

# Provisional Skill for Priority Labeling

## Purpose
Evaluate email conditions to assign priority labels (P0-P3) while resolving conflicts between service failures, deadlines, and executive urgency.

## When to Use
When analyzing email content to determine priority based on service impact, deadlines, and sender urgency.

## Inputs / Expected Context
- Email content with explicit indicators of service failure (a), business impact (b), workarounds (c), deadlines (d), sender role (e), and urgency requests (f)

## Workflow
1. Check if a (service failure) AND b (business affected) AND c (no workaround) are all true → should trigger P0
2. If d (deadline) is true, evaluate whether it overrides other conditions
3. [reuse skill: executive-urgent-action-p0 | when: e AND f | provides: P0 priority override]
4. If all conditions fail, default to P3 (or P2 based on observed discrepancies)

## Verification
- Confirm condition evaluation order matches the priority hierarchy
- Validate P0 assignment when e AND f are true via reuse reference
- Test edge cases where deadlines (d) conflict with service failures (a,b,c)

## Constraints / Guardrails
- Condition hierarchy may require reordering to resolve P0/P2 conflicts
- Default priority may need clarification (P2 vs P3)
- Deadline (d) may have ambiguous priority mapping

## Output
Priority label (P0-P3) based on condition evaluation
