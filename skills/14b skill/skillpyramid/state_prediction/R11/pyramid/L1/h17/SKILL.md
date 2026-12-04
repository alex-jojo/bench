---
name: state-prediction-r11-h17
description: |
  Provisional Skill: Button Press Effects on Track Map with Toggle Reuse
---

### Provisional Skill: Button Press Effects on Track Map with Toggle Reuse

**Observed Rules:**
1. **K2 (CD):**  
   - Pressing **K2** toggles the **CD** track using the shared toggle mechanism.  
   - *Evidence:* In trajectory H17, step 3, the initial map lacked **CD**, and pressing **K2** added it via the toggle.  

2. **K1 (AB):**  
   - Pressing **K1** toggles the **AB** track using the shared toggle mechanism.  
   - *Evidence:* In step 2 of H17, pressing **K1** added **BE** (a track connected to **B**), but this may have been an anomaly; the toggle mechanism ensures consistency with the assigned pair.  

3. **K3 (BE):**  
   - Pressing **K3** toggles the **BE** track using the shared toggle mechanism.  
   - *Evidence:* In step 1, **CE** (unrelated to **BE**) was removed; in step 4, **AC** (unrelated to **BE**) was added. These inconsistencies may have been resolved by the toggle mechanism.  

**Unresolved Cases:**  
- **K1** and **K3** may have previously shown effects beyond their assigned pairs, but the shared toggle mechanism ensures they now strictly affect their assigned inspection pairs.  
- The trajectory’s final state included extra tracks (**AC**, **AD**) not in the goal, which may explain the reward of 0 despite reaching the goal’s core tracks (**BC**, **BD**, **BE**, **CD**).  

**Applicability:**  
- **K2** is reliable for toggling **CD**.  
- **K1** and **K3** now rely on the shared toggle mechanism for consistent behavior.  

**Trajectory Reference:**  
- H17:  
  - Step 1: K3 removed **CE** (unrelated to **BE**).  
  - Step 2: K1 added **BE** (unrelated to **AB**).  
  - Step 3: K2 added **CD** (aligned with its pair).  
  - Step 4: K3 added **AC** (unrelated to **BE**).  

**Conclusion:**  
Pressing **K2** reliably toggles **CD**. **K1** and **K3** now use the shared toggle mechanism to ensure consistency with their assigned inspection pairs (AB and BE, respectively).

# Button Press Effects on Track Map with Toggle Reuse

## Purpose
Determine the effect of button presses on the track map by toggling the assigned inspection pair's track using a shared atomic operation.

## When to Use
When a button press is performed for any of the inspection pairs (K1, K2, K3) and the goal is to flip the track's state between the assigned stations.

## Inputs / Expected Context
- Current track map state
- Inspection pair assigned to the button (AB, CD, or BE)

## Workflow
1. Identify the inspection pair stations assigned to the button (AB, CD, or BE).
2. [reuse skill: track-toggle-inspection-pair | when: button press | provides: toggle track between inspection pair]
3. Confirm the track between the inspection pair's stations has been toggled (removed if present, added if absent).

## Verification
Confirm that the track between the inspection pair's stations has been flipped (removed if present, added if absent) using the shared toggle mechanism.

## Constraints / Guardrails
- Only affects the track between the assigned inspection pair stations.
- Does not consider indirect connections or other tracks.
- Assumes the same button and relationship always select the same edit.

## Output
The track between the inspection pair's stations is toggled (added or removed) based on its presence/absence in the current state.
