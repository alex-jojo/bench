---
name: mx-mx12-h13
description: |
  Determines email priority using shared condition evaluation for P0 and handles executive/urgent triggers for P2
---

# MX-mx12-h13 Priority Determination

## Purpose
Evaluates email priority using shared condition checks for P0 and handles executive/urgent triggers for P2 when no higher-priority conditions exist.

## When to Use
When determining email priority under the policy's condition hierarchy. This skill delegates P0 evaluation to a shared atomic skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Sender is an executive
- f: Explicit urgent request

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 trigger]
2. If P0 is triggered, assign **P0**
3. Else, check if (e OR f) is true (executive sender or urgent request)
4. If true, assign **P2**
5. Else, check if d is true (deadline stated)
6. If true, assign **P1**
7. Else, default to **P3**

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Ensure P2 is assigned for executives/urgent requests without higher-priority conditions. Validate P1 for deadlines and P3 as default.

## Constraints / Guardrails
- Must evaluate P0 conditions first in priority hierarchy
- Handles executive/urgent triggers only when no higher-priority conditions exist
- Preserves original logic for P2/P1/P3 when P0 conditions are not met

## Output
Priority level (P0, P1, P2, or P3) based on condition evaluation
