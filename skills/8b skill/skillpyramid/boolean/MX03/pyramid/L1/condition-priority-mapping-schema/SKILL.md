---
name: condition-priority-mapping-schema
description: |
  Abstract framework for determining email urgency based on ordered condition evaluation and priority mapping.
---

# Condition-Priority Mapping Schema for Email Urgency

## Purpose
Determine email priority (P0-P3) by evaluating conditions in sequence, with the first true condition dictating the priority.

## When to Use
When assessing email urgency based on service failures, customer impact, deadlines, and sender authority.

## Inputs / Expected Context
- Facts: a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive sender), f (urgent request)
- Priority mapping rules: P0 > P1 > P2 > P3

## Workflow
1. **Condition 1**: `(a AND b) OR c OR d OR e OR f`  
   - **Priority**: P1 (service failure, customer impact, or urgent factors)  
   - **Override**: Deadline (d) or executive sender (e) may elevate to P0 if conditions 2/3 apply.

2. **Condition 2**: `(d AND f) OR (a AND c)`  
   - **Priority**: P0 (deadline + urgent request, or service failure + no workaround)  
   - **Override**: Conflicts with Condition 1 if evaluated first.

3. **Condition 3**: `(e AND f) OR (a AND b)`  
   - **Priority**: P2 (executive + urgent request, or service failure + customer impact)  
   - **Override**: Conflicts with Condition 1 if evaluated first.

4. **Default**: P3 (no conditions met)  
   - Apply if all conditions (a, b, c, d, e, f) are false.

## Verification
- Confirm the first true condition in the ordered sequence.
- Validate that overrides (e.g., deadlines) are evaluated after their respective conditions.

## Constraints / Guardrails
- **Order matters**: Conditions are evaluated sequentially; earlier conditions override later ones.
- **No default overrides**: P3 is only used if all conditions are false.
- **Urgency hierarchy**: Explicit urgent requests (f) and deadlines (d) take precedence over service failures (a) when mapped correctly.

## Output
Priority level (P0-P3) based on the first true condition in the ordered evaluation.
