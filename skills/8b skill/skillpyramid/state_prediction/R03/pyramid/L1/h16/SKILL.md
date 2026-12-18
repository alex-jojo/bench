---
name: state-prediction-r03-h16
description: |
  Skill: Track Toggle by Inspection Pair with Presence Check
---

### Skill: Track Toggle by Inspection Pair with Presence Check  
**Rules:**  
- **K1 (AB)** toggles **BE**.  
- **K2 (CD)** toggles **BD**.  
- **K3 (BE)** toggles **BC**.  

**Applicability:**  
- Pressing **K1** removes **BE** (step 1) and later adds **AC** (step 4).  
- Pressing **K2** removes **BD** (step 3) and adds **CD** (step 5) and **AE** (step 6).  
- Pressing **K3** removes **BC** (step 2).  

**Workflow:**  
1. [reuse skill: track-presence-check | when: inspecting initial map state | provides: direct/indirect/disconnected classification]  
   - Classify the pre-press relationship of the inspection pair (e.g., K1: AB) using track-presence-check.  
2. Based on the inspection pair (e.g., K1: AB), determine the toggle target using the button's fixed rule (e.g., K1 → BE).  
3. Execute the toggle operation (add/remove track) as per the rule.  

**Unresolved Cases:**  
- The inspection pair (e.g., K1: AB) does not directly correspond to the toggled track (e.g., BE). This contradicts the stated rule that the inspection pair selects the relationship.  
- The trajectory implies the toggle target depends on the current map state, not the inspection pair. For example, K1 toggles BE in step 1 but AC in step 4.  

**Observations:**  
- The skill is supported by the trajectory's steps, where each button press removes/adds a specific track (BE, BD, BC) regardless of the inspection pair.  
- This contradicts the initial assumption that inspection pairs directly map to tracks (e.g., K1: AB → AB).  
- The terminal reward (goal achieved) confirms the sequence of toggles is valid.  

**Untested Possibility:**  
- The inspection pair might indirectly influence the toggle target via the current map state (e.g., K1 toggles BE when it’s present, AC when it’s absent).  
- The rule table may require dynamic evaluation of the map state, not static track associations.  

**Citation:**  
Trajectory H16: Steps 1–6 demonstrate toggle targets (BE, BC, BD, AC, CD, AE) independent of the inspection pair's stated relationship.
