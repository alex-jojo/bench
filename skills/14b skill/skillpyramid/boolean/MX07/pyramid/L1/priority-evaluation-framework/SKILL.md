---
name: priority-evaluation-framework
description: |
  **High-level pattern for determining email priority based on hierarchical condition checks**
---

# Priority Evaluation Framework

## Purpose
Evaluate the priority of an email (P0-P3) by sequentially checking conditions for urgency, deadlines, executive involvement, business impact, and workarounds according to a predefined hierarchy.

## When to Use
When assessing the priority of an email based on its content and metadata, following the organization's stated policy for urgent vs. routine tasks.

## Inputs / Expected Context
- Email content with explicit statements about service failures, deadlines, urgency, business impact, workarounds, and sender role
- Boolean flags for conditions: a (service failure), b (business impact), c (no workaround), d (deadline), e (executive sender), f (explicit urgency)

## Workflow
1. Check if (a AND b AND c AND d) → assign P0
2. Check if (e OR d OR f) → assign P1
3. Check if (b AND c) → assign P1
4. Check if f → assign P0
5. Check if (c AND d) → assign P1
6. Check if b → assign P1
7. If none apply, assign default P3

## Verification
Confirm the assigned priority matches the first condition in the sequence that evaluates to true, with higher-priority conditions overriding lower ones.

## Constraints / Guardrails
- Conditions must be evaluated in strict sequence as defined
- Executive status (e) only influences priority when combined with urgency (f) or deadlines (d)
- Explicit urgency (f) overrides lower-priority conditions unless explicitly constrained by sender directives
- Deadlines (d) are always counted but may be overridden by higher conditions

## Output
Priority label (P0-P3) based on the evaluated conditions and their hierarchical precedence
