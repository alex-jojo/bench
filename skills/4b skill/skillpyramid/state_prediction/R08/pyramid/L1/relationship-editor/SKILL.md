---
name: relationship-editor
description: |
  Delegates pre-press relationship analysis and track edit application to the relationship-analyzer skill.
---

# Relationship Editor

## Purpose
Delegates pre-press relationship analysis and track edit application to the relationship-analyzer skill.

## When to Use
When analyzing an inspection pair to determine the track edit based on its pre-press relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state

## Workflow
[reuse skill: relationship-analyzer | when: analyzing an inspection pair to determine the track edit based on its pre-press relationship | provides: determines pre-press relationship and applies track edit]

## Verification
Confirm the track is modified according to the pre-press relationship and the applied edit rule.

## Constraints / Guardrails
- Only applies to direct relationships for track removal.
- Assumes the track exists in the pre-press state for direct relationships.
- Preserves other track modifications from other inspection pairs.

## Output
Updated track map with the applied edit based on the inspection pair's pre-press relationship.
