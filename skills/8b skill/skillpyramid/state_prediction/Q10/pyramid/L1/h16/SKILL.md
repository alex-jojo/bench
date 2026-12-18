---
name: state-prediction-q10-h16
description: |
  Skill: Applies key-specific rearrangement rules for K1, K2, K3 using position-case detection from shared skill
---

# Skill: Rearrangement Rules for Keys K1, K2, K3

## Purpose
Applies key-specific rearrangement rules for K1 (G), K2 (B), and K3 (R) using position-case detection from the shared skill.

## When to Use
- When executing key presses for K1, K2, or K3
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1, K2, or K3) and its associated color (G, B, or R)
- Predefined rules for each key-color combination

## Workflow
1. **Detect Position Case and Apply Rule**: [reuse skill: position-case-detection-and-rearrangement | when: {color} {case} | provides: key-specific rearrangement]  
   - For K1 (G): Use "G" as the color and detect BOTH_LEFT/SPLIT/BOTH_RIGHT cases  
   - For K2 (B): Use "B" as the color and detect BOTH_LEFT/SPLIT/BOTH_RIGHT cases  
   - For K3 (R): Use "R" as the color and detect BOTH_LEFT/SPLIT/BOTH_RIGHT cases  
2. **Update Queue**: Reorder the queue according to the applied rule  

## Verification
- Confirm the new queue matches expected transformations from recorded examples  
- Ensure the same key and case consistently apply the same rule within an instance  

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances  
- Unresolved cases (e.g., K2 SPLIT) require additional observations  
- The same key and case always use the same rule within an instance  

## Output
- Updated queue after applying the key's rearrangement rule for the detected case
