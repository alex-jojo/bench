---
name: od-od06-h06
description: |
  Applies "Double points" promotion when new member (a) and member (b) conditions are met
---

# Double Points Promotion

## Purpose
Selects "Double points" promotion when a customer has zero prior orders (a) and is a member (b). This skill delegates condition evaluation to a shared logic module.

## When to Use
- When evaluating promotions for new members
- When conditions a (zero prior orders) and b (membership) are both true
- When "Double points" is the desired promotion outcome

## Inputs / Expected Context
- Fact a: Customer has zero prior orders
- Fact b: Customer is a member
- Condition evaluation logic from condition-evaluation-logic

## Workflow
1. Check if a AND b are true
2. [reuse skill: condition-evaluation-logic | when: a AND b | provides: promotion selection]
3. If condition is met, apply "Double points" promotion
4. If not, allow higher-priority conditions to override

## Verification
- Confirm "Double points" is selected when both a and b are true
- Validate that condition evaluation follows the specified order
- Ensure no duplicate condition checks occur

## Constraints / Guardrails
- Only applies to new members (a) and members (b)
- Cannot override condition evaluation order
- Requires proper condition sequencing in parent logic

## Output
"Double points" promotion when a AND b are true, otherwise delegates to higher-priority conditions
