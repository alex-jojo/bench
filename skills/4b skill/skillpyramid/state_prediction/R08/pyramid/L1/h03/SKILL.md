---
name: state-prediction-r08-h03
description: |
  Applies track modifications for inspection pairs by determining their pre-press relationships and using the relationship-analyzer for consistent edits.
---

# State Prediction R08 H03

## Purpose
Applies track modifications for inspection pairs by determining their pre-press relationships and using the relationship-analyzer for consistent edits.

## When to Use
When analyzing inspection pairs (e.g., AB, CD, BE) to determine track edits based on pre-press relationships.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Trajectory evidence of prior actions

## Workflow
1. For K1 (AB), determine relationship and apply edit using:  
   [reuse skill: relationship-analyzer | when: AB | provides: determine relationship and edit]
2. For K2 (CD), determine relationship and apply edit using:  
   [reuse skill: relationship-analyzer | when: CD | provides: determine relationship and edit]
3. For K3 (BE), determine relationship and apply edit using:  
   [reuse skill: relationship-analyzer | when: BE | provides: determine relationship and edit]

## Verification
Confirm track modifications align with relationship-analyzer's output for all inspection pairs. Validate that added tracks (e.g., AB) and removed tracks (e.g., CD, BE) match trajectory evidence.

## Constraints / Guardrails
- Relationship-analyzer handles all relationship types (direct/indirect/disconnected) for inspection pairs.
- Preserves other track modifications from concurrent inspection pairs.
- Assumes valid pre-press track states for relationship determination.

## Output
Track map updates based on relationship-analyzer's analysis of inspection pairs and trajectory evidence.
