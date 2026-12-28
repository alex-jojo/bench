---
name: state-prediction-r12-h06
description: |
  Skill Output
---

### Skill Output

The supported rules for the button presses are as follows:  
- **K2 (CD)**: When the relationship of the inspection pair (CD) is **direct**, remove the track between CD. When **disconnected**, add the track between CD.  
- **K3 (BE)**: When the relationship of the inspection pair (BE) is **direct**, remove the track between BE. When **disconnected**, add a track that connects stations **not directly related to BE** (e.g., AD or BD).  
- **K1 (AB)**: When the relationship of the inspection pair (AB) is **direct**, remove the track between AB.  

**Unresolved Cases**:  
- Pressing **K3** when the relationship is **direct** (e.g., BE is present) sometimes results in adding a track unrelated to BE (e.g., AD), contradicting the rule to remove BE.  
- Pressing **K1** when the relationship is **direct** (AB is present) sometimes results in removing a track unrelated to AB (e.g., BE), suggesting the rule may not consistently apply.  

**Evidence**:  
- Step 1: K2 (CD) is **disconnected** → add CD.  
- Step 4: K2 (CD) is **direct** → remove CD.  
- Step 5: K3 (BE) is **disconnected** → remove BE.  
- Step 6: K3 (BE) is **disconnected** → add BD.  
- Step 3: K1 (AB) is **direct** → remove BE (unrelated to AB).  

**Conclusion**: The rules are consistent for K2 and K3 when the relationship is direct or disconnected, but K1’s behavior and K3’s inconsistent edits (e.g., adding AD instead of removing BE) suggest unresolved cases. The final goal (AB, AD, BC, BD) is achieved within the budget, confirming the edits align with the goal.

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
[reuse skill: button-press-track-edit | when: inspection pair and pre-press relationship | provides: track edit based on relationship]

## Verification
Check if the track map state reflects the desired connectivity after the edit based on the pre-press relationship.

## Constraints / Guardrails
- Edits must be based solely on the pre-press relationship of the inspection pair.
- No additional factors (e.g., other tracks) should influence the edit decision.
- The edit must target a track that directly or indirectly connects the inspection pair stations.

## Output
Modified track map state with the applied track edit based on the pre-press relationship of the inspection pair.
