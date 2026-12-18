---
name: state-prediction-r10-h17
description: |
  Determines the pre-press relationship of inspection pairs using track presence checks.
---

# State Prediction R10 H17  

## Purpose  
Classifies the pre-press relationship (direct/indirect/disconnected) for inspection pairs using track presence checks.  

## When to Use  
When evaluating the initial state of inspection pairs (AB, CD, BE) before any button press.  

## Inputs / Expected Context  
- Initial map state tracks: ["AD", "AE", "BC", "DE"]  
- Inspection pair (e.g., AB, CD, BE)  

## Workflow  
1. Verify initial tracks are ["AD", "AE", "BC", "DE"].  
2. For the inspection pair:  
   - [reuse skill: track-presence-check | when: initial state | provides: track existence]  
3. If the track exists → **Direct** relationship.  
4. If the track does not exist → **Disconnected** relationship.  
5. **Indirect** relationships are not applicable here, as the initial state lacks connecting tracks for AB, CD, or BE.  

## Verification  
- Confirm initial tracks match ["AD", "AE", "BC", "DE"].  
- Validate classification via track-presence-check for AB, CD, BE.  

## Constraints / Guardrails  
- Only applies to the initial map state.  
- Relies on track-presence-check for track existence evaluation.  
- Assumes inspection pairs are explicitly checked for presence.  

## Output  
- "disconnected" for AB, CD, BE (initial state lacks these tracks).  
- "direct" if the track exists in the initial state.
