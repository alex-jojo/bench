---
name: multi-select-gb08-r05
description: |
  Provisional Skill for Gift Packing (Instance: R05) with courier cushioning delegation
---

# Provisional Skill for Gift Packing (Instance: R05)

## Purpose
Pack required items a (Tea) and b (Cookies) while delegating courier-specific cushioning to a shared skill

## When to Use
Triggered for gift packing tasks where items a and b are always required, with optional courier delivery

## Inputs / Expected Context
- Observation of order attributes (courier, birthday, etc.)
- Access to shelf items a (Tea), b (Cookies), and f (Extra cushioning pad)
- Task status indicating open packing session

## Workflow
1. [reuse skill: include-extra-cushioning-pad-for-courier | when: courier: true | provides: adds item f]
2. Pack item a (Tea) first (earns 1 point on first successful pack)
3. Pack item b (Cookies) second (earns 1 point on first successful pack)
4. Avoid packing any other items (c, d, e, f, y, x) unless explicitly required by other conditions
5. Seal the box only when it contains exactly one unit of a and b (and optionally f if courier: true)

## Verification
- Confirm box contains a and b (1 unit each)
- Verify item f is present if courier: true (via reuse skill)
- Ensure no extra items are packed beyond required quantities

## Constraints / Guardrails
- Only applies to gift packing scenarios with a and b as core items
- Delegates courier-specific logic to include-extra-cushioning-pad-for-courier
- Maintains original restriction against packing other items unless explicitly required

## Output
A gift box containing exactly one unit of a (Tea) and b (Cookies), with optional f (Extra cushioning pad) when courier delivery is requested
