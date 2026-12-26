---
name: state-prediction-r12-h02
description: |
  Predicts station relationships before a button press using track connectivity analysis
---

### Skill: Station Relationship Predictor

**Purpose**  
Predict the relationship (direct/indirect/disconnected) between two stations before a button press by reusing track connectivity logic.

**When to Use**  
- When assessing station connectivity prior to a deterministic track toggle  
- When the map state is fully known and inspection pairs are defined  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  
- Button action that toggles the specified track  

**Workflow**  
1. **Reuse Track Checker**: [reuse skill: track-relationship-checker | when: assessing station connectivity | provides: direct/indirect/disconnected classification]  
2. **Predict Outcome**: Use the classification result to determine the relationship **before** the button press affects the map state  
3. **Handle Ambiguity**: Default to "disconnected" if indirect paths cannot be verified due to incomplete map data  

**Verification**  
- Confirm the classification matches the pre-press map state  
- Validate that indirect routes are evaluated through all possible intermediate stations  

**Constraints / Guardrails**  
- Only evaluates current map state; does not account for button press effects  
- Requires complete and accurate map data for reliable predictions  
- Assumes deterministic button behavior as defined in `inspection_pairs`  

**Output**  
- "direct" if the track exists in the current map  
- "indirect" if connected via other tracks  
- "disconnected" if no route exists
