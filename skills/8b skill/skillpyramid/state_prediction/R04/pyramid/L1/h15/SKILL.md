---
name: state-prediction-r04-h15
description: |
  Determines button press effect based on track relationship classification
---

### Skill: Button Press Effect Based on Track Relationship Classification

**Supported Rules**  
1. **Classification First**: Use [reuse skill: track-relationship-classifier | when: pre-button-press | provides: direct/indirect/disconnected] to determine the current relationship between the inspection pair.  
2. **Direct Connection**: If classified as **direct**, the button removes the track.  
3. **Disconnected**: If classified as **disconnected**, the button adds the track.  
4. **Indirect Connection**: If classified as **indirect**, the button adds the track (untested behavior in trajectory).  

**Applicability**  
- Applies to `inspection_pairs` mapping. For example:  
  - **K1 (AB)**: Classify as direct (track present), disconnected (track absent with no indirect route), or indirect (track absent but connected via other tracks).  
  - **K2 (CD)**: Check for indirect routes (e.g., via `DE` and `AE`).  
  - **K3 (BE)**: Check for indirect routes (e.g., via `BC` and `AE`).  

**Unresolved Cases**  
- **Indirect Connections**: Classifier identifies indirect routes, but trajectory steps show inconsistent behavior (e.g., `K1` in Step 2 appears disconnected despite potential indirect routes).  

**Evidence from Trajectory**  
- **Step 1 (K3: BE)**: Classified as direct → removed after press.  
- **Step 2 (K1: AB)**: Classified as disconnected → added after press (trajectory shows removal, indicating inconsistency).  
- **Step 3 (K3: BE)**: Classified as disconnected → added after press (trajectory shows `DE` added instead).  
- **Step 8 (K2: CD)**: Classified as direct → removed after press.  

**Conclusion**  
The skill delegates classification to `track-relationship-classifier` and applies button effects based on the result. Indirect routes are possible but untested in this instance.  

## Workflow  
1. **Classify Relationship**: Use [reuse skill: track-relationship-classifier | when: pre-button-press | provides: direct/indirect/disconnected] to evaluate the current state of the assigned pair.  
2. **Apply Toggle Logic**:  
   - **Direct**: Remove the track.  
   - **Disconnected**: Add the track.  
   - **Indirect**: Add the track (untested behavior).  

## Verification  
- Confirm classification aligns with `track-relationship-classifier` output.  
- Validate button effect matches inspection_pairs (track added if absent, removed if present).  
- Ensure consistency with trajectory examples (e.g., K1: AB becomes direct when track is present).  

## Constraints / Guardrails  
- Classification is based solely on the map state **before** the button press.  
- Relies on `track-relationship-classifier` for connectivity analysis.  
- Does not account for button effects (toggling) or future state changes.  
- Assumes valid track-relationship-classifier implementation for indirect path detection.  

## Output  
- **direct**: Track exists between assigned pair → button removes it.  
- **indirect**: No direct track but stations are connected via other tracks → button adds it.  
- **disconnected**: No direct or indirect path exists → button adds it.
