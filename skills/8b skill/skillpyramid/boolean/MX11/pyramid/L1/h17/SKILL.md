---
name: mx-mx11-h17
description: |
  Determines priority based on criticality factors, delegating executive urgency checks to a specialized skill
---

# Email Priority Determination

## Purpose
Assigns priority levels (P0-P3) based on email criticality factors, delegating executive urgency checks to a specialized skill

## When to Use
- Emails requiring priority classification
- Scenarios where executive sender or urgent requests need special handling

## Inputs / Expected Context
- Email content analysis results
- Identified facts: c (no workaround), e (executive sender), f (urgent request), d (deadline), a (service failure), b (customer impact)

## Workflow
1. If no workaround (c = true), prioritize as P0
2. If service failure (a = true) or customer impact (b = true) or deadline (d = true), prioritize as P1
3. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
4. Default to P3 for non-critical emails

## Verification
- Confirm P0 when no workaround (c) is present
- Validate P1 for service failures (a), customer impact (b), or deadlines (d)
- Ensure P2 when executive sender (e) or urgent request (f) is detected (only if c = false and a/b/d = false)
- Default to P3 for non-critical emails

## Constraints / Guardrails
- P0 overrides all other conditions when c = true
- Executive urgency (e/f) only triggers P2 when c = false and higher-priority conditions (a/b/d) are not met
- Maintains original priority hierarchy while delegating executive checks

## Output
Priority level (P0-P3) based on email criticality factors
