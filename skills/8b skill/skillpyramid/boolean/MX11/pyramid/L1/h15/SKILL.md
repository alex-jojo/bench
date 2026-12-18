---
name: priority-assessment
description: |
  Determines email priority based on service failure, customer impact, deadlines, and executive urgency
---

# Priority Assessment

## Purpose
Evaluates email priority using a structured decision tree based on service failure, customer impact, deadlines, and executive urgency.

## When to Use
- Emails requiring priority classification
- Scenarios needing structured decision-making for priority assignment

## Inputs / Expected Context
- Email content analysis
- Sender information
- Deadline information
- Workaround availability

## Workflow
1. If no workaround available (c = true), assign P0
2. If deadline exists (d = true), assign P1
3. [reuse skill: executive-urgency-check | when: (e OR f) | provides: P2 priority check]
4. If executive sender (e) or urgent request (f) detected, assign P2
5. Default to P3 if none of the above conditions are met

## Verification
- Confirm P0 when no workaround (c) is present
- Ensure P1 when deadline (d) exists without overriding conditions
- Validate P2 when executive sender (e) or urgent request (f) is detected
- Default to P3 for all other scenarios

## Constraints / Guardrails
- Condition order is critical: c > d > (e/f)
- Executive urgency check must occur after deadline evaluation
- Does not override service failure (a) or customer impact (b) when they trigger higher conditions

## Output
Priority level P0, P1, P2, or P3
