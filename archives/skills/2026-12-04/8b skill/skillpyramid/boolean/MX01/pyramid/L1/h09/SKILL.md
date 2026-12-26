---
name: mx-mx01-h09
description: |
  Determines email priority when business impact (b) and urgent request (f) conditions co-occur by delegating to the standardized condition evaluation process
---

## Purpose
Identifies P0 priority when both business impact (b) and urgent request (f) conditions are met by leveraging the standardized condition evaluation process

## When to Use
- When assessing emails with simultaneous business impact (b) and urgent request (f)
- When prioritizing emails with executive sender (e) and deadline (d) in combination with business impact

## Inputs / Expected Context
- Email content containing facts: business impact (b), urgent request (f), executive sender (e), deadline (d)

## Workflow
1. [reuse skill: condition-evaluation-priority | when: priority determination | provides: ordered condition checking]

## Verification
- Confirm P0 is selected when both b and f are true
- Ensure P0 overrides other conditions when f is present

## Constraints / Guardrails
- Must use condition-evaluation-priority for core logic
- Cannot override the ordered condition evaluation sequence
- Only applicable when both business impact (b) and urgent request (f) conditions are explicitly present

## Output
- Priority level: P0 (highest), P1, P2, or P3 (lowest)
