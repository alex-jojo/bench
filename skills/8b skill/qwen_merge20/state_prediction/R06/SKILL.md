

```markdown
# Track Map Button Interaction Skill

## Application Procedure
1. **Identify the Button and Inspection Pair**:  
   - Use `inspection_pairs` to map the button to its assigned track (e.g., K1 → AB, K2 → CD, K3 → BE).  
   - Determine the **pre-press state** of the inspection pair's track (present/absent).  

2. **Classify Pre-Press Relationship**:  
   - **Direct**: Track exists between the inspection pair (e.g., AB is present).  
   - **Indirect**: Track is absent but stations are connected via other tracks (e.g., AC and AE exist, enabling A-B connectivity).  
   - **Disconnected**: Track is absent and no indirect route exists (e.g., no tracks connect A-B).  

3. **Apply Toggle Rule**:  
   - If the inspection pair's track is **absent**, **add** it.  
   - If the inspection pair's track is **present**, **remove** it.  
   - **Keep all other tracks unchanged** during the toggle.  

4. **Post-Press Validation**:  
   - Check if the toggle aligns with the expected behavior (e.g., K2 toggles CD).  
   - If anomalies occur (e.g., non-inspection tracks are modified), document as unresolved cases.  

---

## Conditional Rules
### Button-Specific Behavior
- **K1 (AB)**:  
  - Toggles the **AB** track.  
  - **Pre-press Classification**:  
    - Direct: AB exists.  
    - Indirect: AB is absent but connected via other tracks (e.g., AC, AE).  
    - Disconnected: AB is absent and no indirect route exists.  

- **K2 (CD)**:  
  - Toggles the **CD** track.  
  - **Pre-press Classification**:  
    - Direct: CD exists.  
    - Indirect: CD is absent but connected via other tracks (e.g., AC, AD).  
    - Disconnected: CD is absent and no indirect route exists.  

- **K3 (BE)**:  
  - Toggles the **BE** track.  
  - **Pre-press Classification**:  
    - Direct: BE exists.  
    - Indirect: BE is absent but connected via other tracks (e.g., BD, DE).  
    - Disconnected: BE is absent and no indirect route exists.  

### Relationship Classification Logic
- **Direct**: Track exists (e.g., AB is present).  
- **Indirect**: Track is absent but stations are connected via other tracks (e.g., AC and AE exist, enabling A-B connectivity).  
- **Disconnected**: Track is absent and no indirect route exists (e.g., no tracks connect A-B).  

---

## Unresolved Cases
1. **Anomalous Track Modifications**:  
   - **K2 (CD)**: Some trajectories show CD being removed when absent (e.g., initial state lacks CD, but K2 press removes AC). This contradicts the toggle rule and may indicate:  
     - **Data inconsistency** (e.g., misrecorded track states).  
     - **Untested rule**: K2 might affect non-inspection tracks (e.g., AC, DE, BC) under specific conditions.  
   - **K1 (AB)**: In some steps, pressing K1 adds CD instead of AB, suggesting potential misalignment between button actions and track toggles.  

2. **Indirect Effects**:  
   - Pressing K2 (CD) may indirectly alter other tracks (e.g., adding DE, BC) when CD is absent. This behavior is not explicitly defined in the problem statement and requires further validation.  

3. **Initial Track State Ambiguity**:  
   - If the initial track list is incomplete (e.g., CD or BE not explicitly listed), the pre-press classification may rely on inferred connectivity. This introduces uncertainty in relationship classification.  

---

## Supported Evidence
- **Consistent Toggle Behavior**:  
  - K1, K2, and K3 reliably toggle their inspection pair tracks in most steps (e.g., K1 adds AB when absent, removes AB when present).  
  - Trajectory steps where the inspection pair track is toggled align with the expected rule (e.g., K3 adds BE when absent).  

- **Terminal Goal Validation**:  
  - If the goal requires specific tracks (e.g., AB and DE), the agent should verify that the toggle sequence achieves the target state.  

---

## Conclusion
The primary rule is that each button toggles its inspection pair track. Pre-press relationships depend on the presence of the track and connectivity via other tracks. While most trajectories support this rule, anomalies (e.g., non-inspection track modifications) remain unresolved. The agent should apply the toggle rule consistently and document discrepancies for further investigation.
```