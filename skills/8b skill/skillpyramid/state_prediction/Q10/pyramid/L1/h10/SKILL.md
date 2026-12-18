---
name: state-prediction-q10-h10
description: |
  Skill: Delegate position case detection and rearrangement to a shared atomic skill, focusing on K1 (G) and K3 (R) transformations
---

# Skill: Apply Position Case Detection and Rearrangement for K1/K3

## Purpose
Delegate position case detection and key-specific rearrangement to a shared atomic skill, focusing on K1 (G) and K3 (R) transformations.

## When to Use
- When executing K1 (G) or K3 (R) presses with defined position cases
- When the color's cards are in positions 1-3 (left half), 4-6 (right half), or split between halves

## Inputs / Expected Context
- Current queue of six cards with distinct IDs
- Target key (K1 for G, K3 for R)
- Predefined rules for K1 (G) and K3 (R) cases

## Workflow
1. **Detect Position Case**:  
   [reuse skill: position-case-detection-and-rearrangement | when: K1 or K3 press | provides: case detection and color-specific rearrangement]  
   - For K1 (G): Handle BOTH_LEFT, SPLIT, and BOTH_RIGHT cases  
   - For K3 (R): Handle BOTH_LEFT and SPLIT cases (BOTH_RIGHT unresolved)  

## Verification
- Confirm the new queue matches expected transformations from recorded examples  
- Ensure consistency with the shared skill's documented rules  

## Constraints / Guardrails
- Rules are consistent within an instance but may vary between instances  
- Unresolved cases (e.g., K3 BOTH_RIGHT) require additional observations  
- The same key and case always use the same rule within an instance  

## Output
- Updated queue after applying K1 (G) or K3 (R) rearrangement rules for the detected case
