---
name: state-prediction-r10-h19
description: |
  Skill: Button Effects and Pre-Press Relationships with Track Presence Check
---

## Purpose
Determines the pre-press relationship (direct/disconnected) for inspection pairs by checking track presence, then applies toggle rules for button presses.

## When to Use
When evaluating the initial state of inspection pairs (AB, CD, BE) before any button press.

## Inputs / Expected Context
- Initial map state tracks: ["AD", "AE", "BC", "DE"]
- Inspection pair (e.g., AB, CD, BE)

## Workflow
1. [reuse skill: track-presence-check | when: evaluating pre-press relationship | provides: direct/disconnected classification]
2. For K1 (AB):  
   - If track exists → **direct** (remove AB)  
   - If track absent → **disconnected** (add AB)  
3. For K2 (CD):  
   - If track exists → **direct** (remove CD)  
   - If track absent → **disconnected** (add CD)  
4. For K3 (BE):  
   - If track exists → **direct** (remove BE)  
   - If track absent → **disconnected** (add BE)  

## Verification
- Confirm track-presence-check returns "disconnected" for AB, CD, BE in initial state.  
- Validate toggle actions align with trajectory observations (e.g., K2 removes CD when present).  

## Constraints / Guardrails
- Only applies to initial map state.  
- Assumes inspection pairs are AB, CD, or BE.  
- Does not handle indirect connections or dynamic state changes beyond single button press.  

## Output
- Pre-press relationship classification (disconnected for AB, CD, BE)  
- Toggle action for each button (add/remove corresponding track)
