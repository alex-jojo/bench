---
name: always-pack-tea-and-cookies
description: |
  Unconditionally includes Tea (a) and Cookies (b) in all gift boxes using a shared base operation
---

# Always Pack Tea and Cookies

## Purpose
Adds Tea (a) and Cookies (b) to the gift box without conditional checks on order attributes. This skill provides a reusable base operation for all gift packing workflows.

## When to Use
- When gift wrapping, first_order, birthday, or courier status is true/false
- As a base requirement for all gift boxes
- Before any conditional packing operations

## Inputs / Expected Context
- No specific input required; this skill operates independently of order attributes

## Workflow
1. [reuse skill: always-pack-tea-and-cookies | when: base_operation | provides: tea_and_cookies]
2. Call `pack("a")` to add Tea
3. Call `pack("b")` to add Cookies
4. Proceed to pack other items based on specific conditions

## Verification
- Confirm box contains exactly one unit of "a" (Tea) and "b" (Cookies)
- No other items should be present from this skill's execution
- Verify the base_operation reuse reference is properly acknowledged

## Constraints / Guardrails
- This skill must be used before any conditional packing operations
- Cannot be combined with skills that conditionally add "a" or "b"
- Must be executed within the 12-call limit
- Cannot be directly referenced by skills that implement their own base operations

## Output
- Box with exactly one unit of "a" (Tea) and "b" (Cookies)
- A verified reuse reference to the base_operation capability
