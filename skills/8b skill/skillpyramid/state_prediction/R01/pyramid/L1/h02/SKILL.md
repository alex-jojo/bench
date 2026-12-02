---
name: state-prediction-r01-h02
description: |
  Skill: Button Effects and Connectivity Classification with Track Toggle Reuse
---

### Skill: Button Effects and Connectivity Classification

**Purpose**  
Determines pre-press station relationships (direct/indirect/disconnected) using track-toggle-classification and evaluates button press effects on connectivity.

**When to Use**  
- Before pressing a button to assess track state and classification.  
- When analyzing discrepancies between inspection_pairs and observed track modifications.  

**Inputs / Expected Context**  
- Current map state (track presence/absence).  
- Inspection pair (e.g., "AB", "CD", "BE").  
- Button action (e.g., "K1", "K2", "K3").  

**Workflow**  
1. **Classify Relationship**:  
   ```text
   [reuse skill: track-toggle-classification | when: check track presence and classify | provides: track state and classification]
   ```  
   Use the classification result to determine the pre-press relationship (direct/indirect/disconnected).  

2. **Evaluate Button Effects**:  
   - Confirm the button toggles the track between its assigned pair (e.g., K3 toggles BE).  
   - Monitor for anomalies (e.g., K3 removing DE) that deviate from inspection_pairs.  

3. **State Transition Analysis**:  
   - Track how toggles affect connectivity (e.g., removing CD disrupts paths for K3).  
   - Prioritize preserving critical tracks (e.g., BE) to avoid budget failure.  

**Verification**  
- Confirm classification matches the map state before the toggle.  
- Validate the toggle action aligns with the track's presence/absence change.  
- Check for anomalies where buttons affect tracks outside their inspection_pair.  

**Constraints / Guardrails**  
- Relies on track-toggle-classification for classification accuracy.  
- Assumes inspection_pairs strictly define button effects unless anomalies are observed.  
- Does not account for indirect paths unless explicitly tracked.  

**Output**  
- Classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- Updated track state after the toggle.  
- Notes on anomalies (e.g., K3 removing DE) that conflict with inspection_pairs.  

**Unresolved Cases**  
- The observed effect of K3 (BE) removing DE contradicts the assumption that buttons only affect their assigned pairs. This could indicate:  
  - **Untested possibility:** Buttons may remove arbitrary tracks (e.g., K3 removes DE).  
  - **Evidence rules out:** Inspection_pairs strictly define button effects (e.g., K3 should only affect BE).
