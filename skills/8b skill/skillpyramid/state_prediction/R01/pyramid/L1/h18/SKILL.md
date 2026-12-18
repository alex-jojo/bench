---
name: state-prediction-r01-h18
description: |
  Classifies button press effects and pre-press relationships using a reusable track connectivity checker
---

### Skill: Button Press Effects and Relationship Classification

**Purpose**  
Classifies button press effects and pre-press relationships using a reusable track connectivity checker.

**When to Use**  
- When evaluating button press outcomes for inspection pairs (AB, CD, BE)  
- When determining pre-press states before applying track toggles  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AB", "AC", "CD", "DE"])  
- Inspection pair (e.g., AB, CD, BE)  
- [reuse skill: track-presence-and-connectivity-checker | when: inspecting pair | provides: direct/indirect/disconnected classification]  

**Workflow**  
1. **Evaluate Track Toggle**:  
   - For each button (K1, K2, K3), determine the inspection pair (AB, CD, BE).  
2. **Classify Pre-Press Relationship**:  
   - Use [reuse skill: track-presence-and-connectivity-checker | when: inspecting pair | provides: direct/indirect/disconnected classification] to determine the pre-press state.  
3. **Apply Toggle**:  
   - Modify the track presence based on the button press (add/remove).  
4. **Post-Press Analysis**:  
   - Re-evaluate connectivity using the updated track configuration.  

**Verification**  
- Confirm the classification matches the current map state and connectivity rules.  
- Validate against observed transitions in trajectories (e.g., H05, H12).  

**Constraints / Guardrails**  
- Requires complete knowledge of the current track configuration.  
- Cannot infer connectivity without explicit track data (e.g., no BFS/DFS logic).  
- Assumes tracks are undirected (AB = BA).  

**Output**  
- **Direct/Indirect/Disconnected**: Pre-press classification for inspection pairs.  
- Updated track configuration after button press.
