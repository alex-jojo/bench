---
name: mx-mx09-h17
description: |
  Determines email priority by reusing the priority-assignment-conditions skill to evaluate six conditions in order
---

# MX-mx09-h17 Priority Assignment

## Purpose
Assigns email priority (P0-P3) by evaluating six conditions using the standardized priority-assignment-conditions skill.

## When to Use
- When assessing email priority based on service failure, customer impact, deadlines, executives, or urgent requests
- When the priority-assignment-conditions skill is available for reuse

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy (P0 > P1 > P2 > P3)

## Workflow
1. [reuse skill: priority-assignment-conditions | when: email priority evaluation | provides: P0-P3 assignment]
2. Return the priority level determined by the referenced skill

## Verification
- Confirm the referenced skill's output matches the expected priority level
- Validate that conditions are evaluated in the correct order (a/b/c > d/e > f)

## Constraints / Guardrails
- **Mandatory Reuse**: Must use the priority-assignment-conditions skill for consistent evaluation
- **Non-Negotiable**: Cannot override the referenced skill's condition order or outcome mapping
- **Ordered Evaluation**: Conditions are strictly evaluated in sequence (1 > 2 > 3) as defined in the referenced skill

## Output
- **P0**, **P1**, **P2**, or **P3** based on the referenced skill's evaluation
