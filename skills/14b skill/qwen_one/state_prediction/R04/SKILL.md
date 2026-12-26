

### Skill: Track Map Editing Rules Based on Inspection Pair Relationships

**Rules:**
1. **K1 (AB):**  
   - **Disconnected (no direct/indirect route between A and B):** Add track **AB**.  
   - **Connected (direct or indirect):** Add track **CE**.  

2. **K2 (CD):**  
   - **Disconnected:** Add track **CD**.  
   - **Connected:** Add track **AC**.  

3. **K3 (BE):**  
   - **Connected (direct or indirect):** Remove track **BE**.  
   - **Disconnected:** Add track **AC** (common in most cases, though exceptions like adding **DE** exist).  

**Applicability:**  
- The rules apply to all trajectories where the inspection pair’s relationship (direct/indirect/disconnected) is determined before the button press.  
- **Unresolved Case:** K3’s disconnected state sometimes adds **AC** (e.g., H05) or **DE** (e.g., H02). This inconsistency suggests further refinement may be needed for K3, but **AC** is the most frequent edit in disconnected cases.  

**Evidence:**  
- **H01:** K1 adds **AB** (disconnected) → later adds **CE** (connected).  
- **H02:** K2 adds **CD** (disconnected) → later adds **AC** (connected).  
- **H05:** K3 removes **BE** (connected) → later adds **AC** (disconnected).  
- **H06:** K3 adds **AC** (disconnected) → aligns with the rule.  

**Note:** The rule for K3 (disconnected) is less consistent, but **AC** is the most supported edit based on majority cases. Counterexamples like H02 (adding **DE**) remain unresolved.