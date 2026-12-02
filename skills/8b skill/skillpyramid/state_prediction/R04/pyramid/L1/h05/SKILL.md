---
name: state-prediction-r04-h05
description: |
  Classifies button-assigned station pairs using track relationship analysis
---

### Skill Output

**Supported Rules:**  
- Uses `track-relationship-classifier` to determine relationships for all buttons (K1, K2, K3) based on current track state  

**Applicability:**  
Applies to all button presses in the instance. Classifies relationships before toggling tracks.  

**Workflow:**  
1. **Identify Button Pair**: Use `inspection_pairs` to determine the station pair for the pressed button (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. **Classify Relationship**:  
   ```text
   [reuse skill: track-relationship-classifier | when: evaluating station pairs | provides: direct/indirect/disconnected classification]
   ```  
3. **Output Classification**: Return the classification (direct/indirect/disconnected) based on the current track state.  

**Verification:**  
- Confirm classification aligns with trajectory examples (e.g., K1: AB becomes direct when track is present)  
- Validate connectivity using existing tracks (e.g., A-B via C-D-E)  

**Constraints / Guardrails:**  
- Classification is based solely on the map state **before** the button press  
- Relies on `track-relationship-classifier` for general connectivity logic  
- Does not account for button effects (toggling) or future state changes  

**Output:**  
- **direct**: Track exists between assigned pair  
- **indirect**: No direct track but stations are connected via other tracks  
- **disconnected**: No direct or indirect path exists
