---
name: mx-email-priority-check
description: |
  Determines email priority using executive urgency logic and other conditions
---

# MX-EMAIL-PRIORITY-CHECK Priority Rule

## Purpose
Evaluates email priority by first checking for executive urgency (e/f) and then assessing service failure, business impact, or deadlines.

## When to Use
- Emails requiring priority classification based on sender, urgency, or operational impact

## Inputs / Expected Context
- Sender's role (e)
- Explicit urgency request (f)
- Service failure (a)
- Customer business impact (b)
- Stated deadline (d)

## Workflow
1. [reuse skill: executive-urgency-check | when: e or f | provides: P2 priority]
2. If no executive/urgent indicators, evaluate other conditions:
   - Check if service failure (a) → P0
   - Check if customer business affected (b) → P1
   - Check if deadline exists (d) → P1
   - Default to P3 if none apply

## Verification
- Confirm P2 when e/f conditions are met
- Ensure P0/P1 override when applicable
- Validate P3 default when no conditions met

## Constraints / Guardrails
- Only applies when higher-priority conditions (a, b, d) are not met
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P2 (when e/f), or P0/P1/P3 based on other conditions
