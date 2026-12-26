---
name: evaluate-ordered-promotion-conditions
description: |
  **Abstract skill for evaluating promotion conditions in order**
---

# Evaluate Ordered Promotion Conditions

## Purpose
Determine the first applicable promotion from four options ("Double points", "CNY 20 off", "Free shipping", or "No promotion") by evaluating three ordered conditions, each with unique fact combinations.

## When to Use
When determining promotions based on customer order facts (a-f) with explicit condition priority.

## Inputs / Expected Context
- Six binary facts (a-f) about the order
- Three pre-defined conditions with unique fact combinations
- Default promotion ("No promotion") if no conditions apply

## Workflow
1. Evaluate condition 1: Check if its specific fact combination is true
2. If true, apply the corresponding promotion and stop evaluation
3. If false, evaluate condition 2 with its unique fact combination
4. If true, apply the corresponding promotion and stop evaluation
5. If false, evaluate condition 3 with its unique fact combination
6. If true, apply the corresponding promotion and stop evaluation
7. If all three conditions are false, apply the default "No promotion"

## Verification
Confirm that the first true condition was evaluated before any subsequent conditions, and that the default was used when no conditions applied.

## Constraints / Guardrails
- Each condition must have a unique, non-overlapping fact combination
- Conditions must be evaluated in strict order
- Default is only applied when all three conditions are explicitly false
- No promotion can be applied if the corresponding condition is not explicitly true

## Output
The first applicable promotion based on the ordered condition evaluation, or "No promotion" if no conditions apply.
