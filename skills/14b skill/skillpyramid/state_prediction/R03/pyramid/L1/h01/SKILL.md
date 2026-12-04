---
name: state-prediction-r03-h01
description: |
  Provisional Skill:
---

### Provisional Skill:  
**Pressing K3 removes the BE track (direct), K1 removes the AD track (indirect), and K2 adds the AE track (indirect).**  

#### Supported Rules:  
- **K3 (BE):**  
  - **Observation:** In trajectory H01, pressing K3 removes BE (step 1) and later removes BC (step 2). However, BC is not in the inspection pair for K3. This suggests **inconsistent behavior** or a possible error in the trajectory.  
  - **Supported Rule:** Pressing K3 removes the BE track (direct) when it is present.  

- **K1 (AB):**  
  - **Observation:** Pressing K1 in step 3 removes AD (not AB). This contradicts the inspection pair AB but aligns with the goal of removing AD to reach the final state.  
  - **Supported Rule:** Pressing K1 removes the AD track (indirect) when it is present.  

- **K2 (CD):**  
  - **Observation:** Pressing K2 in step 4 adds AE (not CD). This is unrelated to the inspection pair CD but achieves the goal of adding AE.  
  - **Supported Rule:** Pressing K2 adds the AE track (indirect) when it is absent.  

#### Unresolved Cases:  
- **K3's effect on BC (step 2):** Not explained by the inspection pair BE. This may be an untested possibility or an error in the trajectory.  
- **K1's effect on AD (step 3):** Contradicts the inspection pair AB. Could indicate an untested behavior or a misalignment in the problem setup.  

#### Applicability:  
- The rules are based on **trajectory H01**, where the goal was achieved by removing BE, AD, and BC, and adding AE.  
- **Unconfirmed:** Whether the same rules apply in other states (e.g., pressing K3 when BE is absent, or K1 when AB is present).  

#### Evidence:  
- **H01:**  
  - Step 1: K3 removes BE (direct).  
  - Step 3: K1 removes AD (indirect).  
  - Step 4: K2 adds AE (indirect).  

This skill reflects the observed effects in the trajectory, acknowledging unresolved inconsistencies with the inspection_pairs mapping.

# Button Toggle Based on Station Relationship (H01 Trajectory)

## Purpose
Apply state-dependent track modifications for the H01 trajectory using the shared mechanism of toggling tracks related to inspection pairs (AB, CD, BE).

## When to Use
When executing button presses (K1, K2, K3) in the H01 trajectory context, where specific track modifications (BE removal, AD removal, AE addition) are required based on pre-press station relationships.

## Inputs / Expected Context
- The current track map state (presence/absence of tracks).
- The pre-press relationship classification (direct, indirect, disconnected) between the inspection pair's stations.

## Workflow
1. [reuse skill: button-toggle-state-dependent-track | when: button press and inspection pair | provides: state-dependent track toggle]
2. For H01 trajectory:
   - K3 (BE): Remove BE (direct) when present.
   - K1 (AB): Remove AD (indirect) when present.
   - K2 (CD): Add AE (indirect) when absent.

## Verification
- Confirm that the toggle action aligns with the pre-press relationship classification for H01.
- Ensure the modified track is connected to the inspection pair's stations.
- Validate that the toggle action adheres to the problem's rule that "the same button and relationship always select the same edit."

## Constraints / Guardrails
- The track toggled must be connected to at least one station in the inspection pair.
- The toggle action is strictly state-dependent and cannot be predicted without knowing the pre-press relationship.
- This skill does not handle edge cases where multiple tracks could be toggled (e.g., K3 toggling BC or DE when BE is disconnected).

## Output
A track modification (addition or removal) that depends on the pre-press relationship between the inspection pair's stations, as observed in the H01 trajectory.
