---
name: email-priority-assignment-hierarchical-evaluation
description: |
  Assign email priority using a hierarchical condition evaluation framework based on predefined boolean facts (a-f)
---

# Email Priority Assignment via Hierarchical Condition Evaluation

## Purpose
Determine email priority (P0-P3) by sequentially evaluating six predefined conditions in a strict order, with the first true condition dictating the final priority level.

## When to Use
When assessing email urgency based on organizational policies that prioritize executive involvement, service failures, business impact, deadlines, and explicit urgency requests.

## Inputs / Expected Context
- Six boolean facts: 
  a (service failure), 
  b (business affected), 
  c (no workaround), 
  d (deadline), 
  e (executive sender), 
  f (urgent request)

## Workflow
1. **Executive Priority Check**: If e (executive sender) is true → assign P0
2. **Critical Failure Check**: If a (service failure) AND b (business impact) AND c (no workaround) → assign P0
3. **Impact + Deadline Check**: If b (business impact) AND d (deadline) → assign P1
4. **Deadline/Urgency Check**: If d (deadline) OR f (urgent request) → assign P2
5. **Default Priority**: If none of the above conditions apply → assign P3

## Verification
Validate that conditions are evaluated in strict sequence and that the first true condition determines the priority. Confirm consistency with test cases (H01-H20) showing different condition combinations.

## Constraints / Guardrails
- Conditions must be evaluated in exact order (e → a+b+c → b+d → d/f)
- No parallel evaluation of conditions
- Default to P3 only when all conditions are false
- Priority levels are strictly determined by the first true condition in the evaluation sequence

## Output
Priority level (P0-P3) assigned based on hierarchical condition evaluation
