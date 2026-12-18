---
name: od-od10-h17
description: |
  Determines promotion for a member customer who ordered via app but failed to meet subtotal or store-brand conditions, defaulting to "No promotion"
---

# Promotion Decision for App Users with Membership

## Purpose
Determine the applicable promotion for a customer who is a member (b) and used the app (c), but failed to meet subtotal (d) or store-brand (e) conditions.

## When to Use
- When a customer is a member (b) and orders via app (c)
- When subtotal (d) or store-brand (e) conditions are not met
- When the order was placed on a weekday (f is false)

## Inputs / Expected Context
- Membership status (b)
- App usage (c)
- Subtotal amount (d)
- Store-brand items presence (e)
- Order day (f)
- Promotion conditions in specified order

## Workflow
1. [reuse skill: sequential-condition-evaluator | when: conditions are evaluated in order | provides: promotion decision]

## Verification
- Confirm "Double points" is excluded when conditions (b AND c) are met but d/e/f fail
- Validate "No promotion" is selected when all conditions fail
- Ensure conditions are evaluated in the specified order

## Constraints / Guardrails
- Requires conditions to be explicitly ordered
- Cannot handle overlapping fact usage
- Default must be specified for all condition combinations

## Output
The promotion label determined by the first true condition or the default
