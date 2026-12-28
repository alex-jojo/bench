---
name: state-prediction-r08-h05
description: |
  Predicts track map changes based on button presses and pre-press relationships using relationship-analyzer.
---

# State Prediction Skill

## Purpose
Predicts track map modifications by applying button-specific rules based on pre-press station relationships using a dedicated relationship analyzer.

## When to Use
When analyzing button presses and their impact on track connectivity between stations.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press track map state
- Button action (e.g., K1, K2, K3)

## Workflow
1. Evaluate the pre-press relationship for the inspection pair using the relationship analyzer:
   - **K1 (AB):**  
     [reuse skill: relationship-analyzer | when: inspection pair AB | provides: determine relationship and apply edit]  
     This analyzes AB's pre-press state to decide whether to remove or add the track.  
   - **K2 (CD):**  
     [reuse skill: relationship-analyzer | when: inspection pair CD | provides: determine relationship and apply edit]  
     This analyzes CD's pre-press state to decide whether to remove or add the track.  
   - **K3 (BE):**  
     [reuse skill: relationship-analyzer | when: inspection pair BE | provides: determine relationship and apply edit]  
     This analyzes BE's pre-press state to decide whether to remove or add the track.  
2. Update the track map according to the button's action.  
3. Verify the post-press state against the goal configuration.

## Verification
Confirm track modifications match the button's rule based on pre-press relationships. Validate final state against the goal.

## Constraints / Guardrails
- Only applies to direct relationships for track removal; does not affect indirect or disconnected pairs.  
- Assumes the track exists in the pre-press state for direct relationships.  
- Maintains existing tracks unless explicitly removed or added.  

## Output
Track map modifications after applying button presses based on pre-press relationships.
