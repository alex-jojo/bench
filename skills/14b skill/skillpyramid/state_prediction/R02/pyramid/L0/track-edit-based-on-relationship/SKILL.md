---
name: track-edit-based-on-relationship
description: |
  Evaluate inspection pair relationship and apply track edit based on button-specific rules.
---

# Track Edit Based on Inspection Pair Relationship

## Purpose
Determine the connectivity state between inspection pair stations and apply a track modification (add/remove) based on predefined rules for the pressed button.

## When to Use
When a button press (K1, K2, or K3) requires modifying tracks based on the pre-press relationship of its assigned inspection pair (AB, CD, or BE).

## Inputs / Expected Context
- Current track map state
- Button pressed (K1, K2, or K3)
- Inspection pair assigned to the button (AB, CD, or BE)
- Predefined rules mapping button/relationship to track edits (defined in higher-level skills)

## Workflow
[reuse skill: track-edit-based-on-relationship | when: relationship evaluation needed | provides: core relationship analysis and edit application]
1. Determine the relationship between the inspection pair's stations:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: Stations are connected through other stations.
   - **Disconnected**: No route exists between the pair.
2. Look up the predefined edit rule for the button and relationship (e.g., K2 removes CD when direct, adds BC when disconnected).
3. Apply the track edit (add/remove) to the specified target track.

## Verification
- Confirm the relationship was evaluated correctly using graph traversal.
- Verify the track edit matches the rule for the button and relationship.
- Ensure the edit was applied to the correct track as defined in higher-level rules.

## Constraints / Guardrails
- Edit targets depend on the button and relationship (defined in higher-level skills).
- Relationship evaluation must be done before the button press.
- Does not handle edge cases where multiple valid edits exist for a relationship.

## Output
A modified track map with the specified track added or removed based on the inspection pair's pre-press relationship and button-specific rules.
