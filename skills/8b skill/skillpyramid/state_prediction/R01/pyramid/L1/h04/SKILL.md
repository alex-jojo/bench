---
name: state-prediction-r01-h04
description: |
  Skill: Button Press Effects on Track Relationships with Reused Connectivity Checker
---

### Skill: Button Press Effects on Track Relationships

**Supported Rules:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Applicability:**  
- Pressing a button adds/removes the track corresponding to its inspection pair.  
- The relationship between the inspection pair stations is determined by the presence/absence of the track before the press.  

**Workflow**  
1. **Pre-Press Relationship Check:**  
   - Use [reuse skill: track-presence-and-connectivity-checker | when: checking pre-press relationship | provides: direct/indirect/disconnected classification] to classify the inspection pair's state.  
2. **Button Press Execution:**  
   - Toggle the track corresponding to the inspection pair (e.g., K1 toggles AB).  
3. **Post-Press Analysis:**  
   - Verify the track toggle aligns with expected behavior (e.g., track presence matches the button's rule).  

**Observations from Trajectory H04:**  
1. **First Step (K2 pressed):**  
   - **Pre-Press Classification:** Disconnected (CD track absent, no alternative paths).  
   - **Post-Press State:** CD track remains absent (contradicts expected toggle).  
2. **Second Step (K3 pressed):**  
   - **Pre-Press Classification:** Disconnected (BE track absent, no alternative paths).  
   - **Post-Press State:** BE track remains absent (inconsistent with toggle logic).  

**Unresolved Cases:**  
- **Rule Inconsistencies:** Toggling may not reliably add/remove tracks (e.g., K2 may affect BC instead of CD).  
- **Indirect Effects:** Added tracks (e.g., BC, BE) may alter connectivity, but their origin is unclear.  

**Verification**  
- Confirm pre-press classification matches the checker's output.  
- Validate post-press track states against expected toggles.  

**Constraints / Guardrails**  
- Relies on accurate track data for pre-press classification.  
- Cannot resolve rule deviations or untested toggle behaviors.  

**Output**  
- **Pre-Press Relationship:** Direct/Indirect/Disconnected (determined via checker).  
- **Post-Press Track State:** Updated track configuration after button press.
