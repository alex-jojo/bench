---
name: od-od02-h03
description: |
  **Skill for Instance H03** with reuse for subtotal validation
---

# Skill for Instance H03

## Purpose
Determine the correct promotion label for an order with specific fact states (a=true, b=false, c=false, d=false, e=true, f=false) by reusing validated subtotal threshold checks

## When to Use
When evaluating promotion eligibility for an order with the following characteristics:
- First order (a=true)
- Regular customer (b=false)
- Placed via Website (c=false)
- Subtotal < CNY 200 (d=false)
- Includes store-brand item (e=true)
- Placed on Wednesday (f=false)

## Inputs / Expected Context
- Order facts: a, b, c, d, e, f
- Access to promotion evaluation context
- [reuse skill: check-subtotal-for-cny20-off | when: evaluating CNY 20 off eligibility | provides: boolean for subtotal ≥ CNY 200]

## Workflow
1. Confirm order facts match: a=true, b=false, c=false, d=false, e=true, f=false
2. Evaluate promotion conditions in order:
   a. Check if any condition combines e (store-brand item) with other facts (e.g., d or f)
   b. If no applicable condition, proceed to default
3. For "CNY 20 off" promotion check: 
   [reuse skill: check-subtotal-for-cny20-off | when: evaluating CNY 20 off eligibility | provides: boolean for subtotal ≥ CNY 200]
4. Since d=false (subtotal=CNY 86), "CNY 20 off" is not applicable
5. Rule out "Double points" based on feedback confirmation
6. Default to "No promotion" as no other conditions apply

## Verification
- Confirm order facts match the specified states
- Validate reuse reference to check-subtotal-for-cny20-off returns false for this case
- Ensure "Double points" is correctly ruled out based on feedback
- Verify default to "No promotion" is appropriate

## Constraints / Guardrails
- Only applies to orders with exact fact states listed
- Depends on correct implementation of check-subtotal-for-cny20-off
- Cannot override feedback-confirmed invalidation of "Double points"

## Output
Final promotion label of "No promotion" for this specific order configuration
