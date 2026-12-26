---
name: state-prediction-r08-h12
description: |
  Skill: Button Actions Based on Inspection Pair Relationships
---

### Skill: Button Actions Based on Inspection Pair Relationships

**Observations from Trajectory H12:**

1. **K2 (CD) when C-D is *indirect* (via B):**  
   - Step 1: Pressing K2 removes **BC** (a track in the indirect path between C and D).  
   - Step 6: Pressing K2 adds **AC** (unrelated to CD, but may be part of a different pattern).  

2. **K2 (CD) when C-D is *disconnected*:**  
   - Step 3: Pressing K2 adds **DE** (connects D to E, a station adjacent to D in the inspection pair).  

3. **K3 (BE) when B-E is *disconnected*:**  
   - Step 2: Pressing K3 removes **AD** (unrelated to BE, but may target a track connected to B or E).  

4. **K3 (BE) when B-E is *indirect* (via D):**  
   - Step 4: Pressing K3 adds **CD** (connects C to D, a station adjacent to D in the inspection pair).  

**Supported Rules:**  
- **Indirect Relationship:** Pressing the button removes a track that forms part of the indirect connection between the inspection pair.  
  - Example: K2 (CD) removes **BC** (part of the C-D path via B).  
- **Disconnected Relationship:** Pressing the button adds a track connecting one station in the inspection pair to a neighboring station.  
  - Example: K2 (CD) adds **DE** (connects D to E).  

**Unresolved Cases:**  
- The action for K2 in Step 6 (adding **AC**) does not align with the above rules, suggesting potential exceptions or additional conditions.  
- K3's actions (Steps 2 and 4) show inconsistent targeting (removing AD vs. adding CD), indicating ambiguity in the rule.  

**Conclusion:**  
When the inspection pair is *indirectly* connected, pressing the button removes a track in the indirect path. When *disconnected*, it adds a track connecting one station in the pair to a neighboring station. However, exceptions exist (e.g., Step 6), requiring further data to refine the rule.  

**Trajectory ID:** H12  
**Cited Observations:** Steps 1, 3, 4, 6.
