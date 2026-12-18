---
name: button-toggle-rule
description: |
  Applies toggle logic to button-press actions based on pre-press relationship classification from track-relationship-classifier.
---

# Button Toggle Rule

## Purpose
Applies toggle logic to button-press actions based on pre-press relationship classification.

## When to Use
- When determining the effect of a button press on track configuration.
- When resolving conflicts between inspection pair rules and map state.

## Inputs / Expected Context
- Current track configuration (explicit tracks present).
- Inspection pair (e.g., "AB", "CD", "BE").
- Map state (stations and existing tracks).

## Workflow
1. [reuse skill: track-relationship-classifier | when: pre-press classification | provides: direct/indirect/disconnected]
2. Based on classification:
   - **Direct**: Toggle the inspection pair's track (e.g., K1 toggles AB).
   - **Indirect/Disconnected**: Follow inspection pair's toggle rule (e.g., K3 toggles BE).

## Verification
- Confirm toggle action matches inspection pair's track when relationship is direct.
- Validate indirect/disconnected cases follow inspection pair's toggle rule.

## Constraints / Guardrails
- Assumes inspection pair's toggle rule applies unless classification indicates conflicting behavior.
- Does not handle exceptions where button effects deviate from inspection pair (e.g., H02 trajectory).

## Output
- Track edit operation (add/remove) based on inspection pair and pre-press relationship.
