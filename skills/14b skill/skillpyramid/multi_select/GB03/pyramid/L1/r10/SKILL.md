---
name: multi-select-gb03-r10
description: |
  Provisional Gift-Packing Skill with Conditional Inclusion Delegation
---

# Provisional Gift-Packing Skill with Conditional Inclusion Delegation

## Purpose
Pack gift boxes based on observed rules for first_order attribute and courier delivery requirements, delegating item inclusion logic to the conditional-item-inclusion skill.

## When to Use
Used during packing when handling orders with known `first_order` status and courier delivery requirements, relying on the conditional-item-inclusion skill for attribute-based item inclusions.

## Inputs / Expected Context
- Current order attributes: `first_order`, `courier`.
- Shelf items available for inclusion.
- Access to the conditional-item-inclusion skill for handling `courier`-based inclusions.

## Workflow
1. Pack item `d` (Tasting sample) if `first_order` is **true**.
2. [reuse skill: conditional-item-inclusion | when: courier is true | provides: include item `f` (Extra cushioning pad)]
3. Do not assume other items are required unless explicitly confirmed by additional trajectories or delegated skills.
4. Seal the box only when all required items (as per established rules and delegated inclusions) are present and no extra items are added.

## Verification
- Confirm that item `d` is included when `first_order: true`.
- Confirm that item `f` is included when `courier: true` via the conditional-item-inclusion skill.
- Ensure that no other items are included unless explicitly required by other conditions or delegated skills.

## Constraints / Guardrails
- This skill only handles inclusion based on `first_order` and delegates `courier`-related logic to the conditional-item-inclusion skill.
- Items not specified by these attributes are not included unless handled by other skills or delegated logic.

## Output
A list of items to include in the gift box based on the current order's attributes, combining direct rules for `first_order` and delegated logic for `courier`-based inclusions.
