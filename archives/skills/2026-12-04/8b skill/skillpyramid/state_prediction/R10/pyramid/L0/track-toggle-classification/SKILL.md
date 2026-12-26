---
name: track-toggle-classification
description: |
  Determines station relationship (direct/disconnected) based on track toggle state before a button press
---

### Skill: Track Toggle Classification

**Purpose**  
Classify station pairs as **direct** (track exists) or **disconnected** (track absent) before a button press, based on the toggle operation's effect.

**When to Use**  
- When analyzing the state of a track between stations in `inspection_pairs` before a button press.  
- When determining connectivity for a pair based on the presence/absence of their direct track.  

**Inputs / Expected Context**  
- Current map state (track presence/absence).  
- Button press action (e.g., K1, K2, K3) and its assigned pair (e.g., AB, CD, BE).  

**Workflow**  
1. Check if the track between the pair exists in the current map.  
2. If the track exists → classify as **direct**.  
3. If the track does not exist → classify as **disconnected**.  
4. Ignore indirect routes (not influenced by button presses).  

**Verification**  
- Confirm classification matches the track's presence/absence before the button press.  
- Ensure no indirect routes are considered for classification.  

**Constraints / Guardrails**  
- Only applies to tracks in `inspection_pairs`.  
- Does not account for indirect connections formed by other tracks.  
- Assumes button presses toggle the track (add/remove) deterministically.  
- Relies on deterministic toggle behavior for K2 (CD) and other inspection pairs.  

**Output**  
- **direct**: Track exists between the pair.  
- **disconnected**: Track is absent and no indirect route exists.
