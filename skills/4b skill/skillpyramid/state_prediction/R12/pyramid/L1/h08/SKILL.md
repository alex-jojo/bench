---
name: state-prediction-r12-h08
description: |
  **Skill Output:**
---

**Skill Output:**

The inspection pair for `K3` (BE) is always associated with adding a track that connects stations **indirectly**. For `K2` (CD), the edit is to **remove** the track if it exists (direct), and for `K1` (AB), the edit is to **remove** the track if it exists (direct). 

**Rules Applied:**
- **K1 (AB):** If the relationship is **direct**, remove the track AB.  
- **K2 (CD):** If the relationship is **direct**, remove the track CD.  
- **K3 (BE):** If the relationship is **direct**, add a track that connects BE via another station (e.g., AD or BD), making the relationship **indirect**.  

**Unresolved Cases:**  
- The action for `K3` (BE) in step 2 (adding AD) and step 6 (adding BD) suggests the edit targets a track that indirectly connects BE, but the exact mechanism is unclear. The evidence rules out a direct relationship for BE in step 2, but the action still adds a track unrelated to BE.  
- The action for `K2` (CD) in step 4 (removing CD) contradicts the before state (CD not present), indicating the edit may target a different track (e.g., CE).  

**Provisional Skill:**  
The button `K3` (BE) consistently adds a track that indirectly connects BE, while `K1` and `K2` remove direct tracks. The relationship before the press determines the edit: direct → remove, indirect → add. However, the exact target track for `K3` remains ambiguous.  

**Trajectory Evidence:**  
- **H08, Step 1:** `K2` (CD) removes CD (direct → remove).  
- **H08, Step 2:** `K3` (BE) adds AD (direct → add indirect track).  
- **H08, Step 3:** `K1` (AB) removes AB (direct → remove).  
- **H08, Step 5:** `K3` (BE) removes BE (direct → remove).  
- **H08, Step 6:** `K3` (BE) adds BD (disconnected → add indirect track).  

**Conclusion:**  
The skill confirms that `K1` and `K2` remove direct tracks, while `K3` adds indirect connections for BE. The action for `K3` is consistent with adding tracks that indirectly connect BE, but the exact target track is not definitively determined by the evidence.

# Button Press Track Edit

## Purpose
Applies track edits to achieve desired connectivity based on the pre-press relationship of inspection pairs.

## When to Use
When a button press requires adjusting track connectivity based on the current state of the inspection pair's relationship.

## Inputs / Expected Context
- Inspection pair (e.g., AB, CD, BE)
- Pre-press relationship (direct/indirect/disconnected) of the inspection pair
- Current track map state

## Workflow
1. Determine the pre-press relationship of the inspection pair (direct/indirect/disconnected).
2. [reuse skill: button-press-track-edit | when: relationship determined | provides: track edit based on pre-press relationship]
3. Update the track map state with the applied edit.

## Verification
Check if the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair.
