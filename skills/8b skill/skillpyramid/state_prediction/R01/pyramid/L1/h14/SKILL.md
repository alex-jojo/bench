---
name: state-prediction-r01-h14
description: |
  Determines pre-press relationship classification by reusing track presence and connectivity logic
---

### Skill: Button Effects Based on Inspection Pairs

**Purpose**  
Classifies pre-press relationships (direct/indirect/disconnected) using reusable track analysis logic.

**When to Use**  
- When evaluating button press effects on inspection pairs (K1, K2, K3)  
- Before applying track toggles to predict connectivity outcomes  

**Inputs / Expected Context**  
- Current track configuration (e.g., ["AB", "AC", "CD", "DE"])  
- Inspection pair (e.g., AB, CD, BE)  
- Button action (K1, K2, K3)  

**Workflow**  
1. **Identify Target Track**:  
   - K1 → AB, K2 → CD, K3 → BE  
2. **Check Pre-Press State**:  
   ```text
   [reuse skill: track-presence-and-connectivity-checker | when: evaluating pre-press state | provides: direct/indirect/disconnected classification]
   ```  
   - Pass current tracks and inspection pair to the checker  
3. **Apply Button Effect**:  
   - Toggle the inspection pair's track (add/remove)  
4. **Post-Press Analysis**:  
   - Verify connectivity changes against goal stations (AD, BD)  

**Verification**  
- Confirm classification matches checker's output  
- Validate toggle logic against observed transitions (e.g., H05, H12)  

**Constraints / Guardrails**  
- Relies on accurate track configuration input  
- Assumes undirected tracks (AB = BA)  
- Cannot resolve ambiguous button effects (e.g., Step 1 anomaly)  

**Output**  
- **Classification**: Direct/Indirect/Disconnected (from checker)  
- **Action Result**: Track toggle status (added/removed)
