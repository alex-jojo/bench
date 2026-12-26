---
name: state-prediction-r04-h05
description: |
  Skill: Button Action Rules Based on Inspection Pair Relationships
---

### Skill: Button Action Rules Based on Inspection Pair Relationships

**Rules:**
1. **K1 (AB):**  
   - **Direct (AB exists):** Remove AB.  
   - **Disconnected (no path between A and B):** Add AB.  
   - *Evidence:* Step 4 (no change when AB was already present, suggesting a possible exception or incomplete rule).  

2. **K2 (CD):**  
   - **Direct (CD exists):** Remove CD.  
   - **Disconnected (no path between C and D):** Add CD.  
   - *Evidence:* Steps 5–6 (added/removal of CD when relationship was disconnected/direct).  

3. **K3 (BE):**  
   - **Direct (BE exists):** Remove BE.  
   - **Disconnected (no path between B and E):** Add a track connecting B or E to another station to create an indirect path.  
   - *Evidence:* Step 2 (added DE to connect B→D→E) and Step 3 (added AC, though its relevance to BE is unclear).  

**Unresolved Cases:**  
- **K3 (BE):** The rule for "indirect" relationships is ambiguous (e.g., Step 3 added AC, which does not directly involve B or E).  
- **K1 (AB):** Step 4 showed no change despite AB being direct, suggesting exceptions or incomplete data.  

**Trajectory Support:**  
- **H05:** Confirmed K2 toggles CD based on direct/disconnected status.  
- **H05:** K3 removed BE (direct) and added DE (indirect), aligning with the rule.  

**Conclusion:**  
The skill prioritizes toggling the inspection pair's track (AB, CD, BE) based on their relationship (direct/disconnected). However, K3's indirect action is less predictable, and K1's behavior requires further validation.
