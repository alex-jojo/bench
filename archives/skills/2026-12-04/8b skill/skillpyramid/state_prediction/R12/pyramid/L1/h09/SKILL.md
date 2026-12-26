---
name: state-prediction-r12-h09
description: |
  Skill: Button Effects on Station Relationships with Track Relationship Checker
---

### Skill: Button Effects on Station Relationships with Track Relationship Checker

**Supported Rules**  
1. **K1 (AB)**:  
   - **Disconnected → Direct**: Pressing K1 adds the track AB if it is absent, connecting A and B directly.  
   - **Indirect → Direct**: If A and B are connected via other stations (e.g., A-E-D-B), pressing K1 removes the indirect route by adding AB, making the relationship direct.  

2. **K2 (CD)**:  
   - **Direct → Disconnected**: Pressing K2 removes the track CD if it exists, disconnecting C and D.  
   - **Disconnected → Direct**: If CD is absent, pressing K2 adds it, creating a direct connection.  

3. **K3 (BE)**:  
   - **Disconnected → Indirect**: Pressing K3 adds the track BE if absent, but if B and E are already connected via other routes (e.g., B-D-E), the relationship remains indirect.  
   - **Indirect → Disconnected**: If BE is absent and B/E are connected via other stations, pressing K3 removes the indirect route by adding BE, but this is not observed in the trajectory.  

**Applicability**  
- The rules apply when the button is pressed on the map state described in the trajectory.  
- **Unresolved Cases**:  
  - Pressing K3 (BE) in the trajectory (step 4) transitions from disconnected to indirect, but the exact mechanism (e.g., adding BE or removing a track) is unclear due to conflicting data.  
  - The trajectory's step 1 shows K1 (AB) adding AE instead of AB, suggesting possible errors in the problem setup or misinterpretation of button effects.  

**Evidence**  
- **Trajectory H09**:  
  - Step 1: K1 (AB) added AB (assumed) to transition A and B from disconnected to direct.  
  - Step 4: K3 (BE) added BD (assumed), making B and E indirectly connected via D.  
  - Step 6: K1 (AB) added AB, transitioning A and B from indirect to direct.  

**Untested Possibility**  
- Pressing K3 might sometimes remove tracks (e.g., BE) if they are present, but this is not confirmed by the trajectory.  

**Conclusion**  
The skill relies on the assumption that each button toggles the track between its assigned stations. Discrepancies in the trajectory (e.g., K1 adding AE) suggest potential errors, but the rules are derived from the observed transitions.

**Workflow**  
1. **Pre-Press Check**:  
   [reuse skill: track-relationship-checker | when: evaluating station relationships | provides: direct/indirect/disconnected classification]  
   - For the inspection pair (e.g., AB), determine the current relationship using the track-relationship-checker.  
2. **Button Press Logic**:  
   - **K1 (AB)**:  
     - If current relationship is disconnected → add AB.  
     - If current relationship is indirect → add AB to make it direct.  
   - **K2 (CD)**:  
     - If current relationship is direct → remove CD.  
     - If current relationship is disconnected → add CD.  
   - **K3 (BE)**:  
     - If current relationship is disconnected → add BE.  
     - If current relationship is indirect → add BE (no change).  

**Verification**  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Does not account for button press effects—only evaluates the current map state.  
- Requires a complete and accurate map state for reliable classification.  
- Relies on track-relationship-checker for accurate relationship determination.  

**Output**  
- Updated map state after applying the button press effect.
