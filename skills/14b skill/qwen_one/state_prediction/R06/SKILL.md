

### Skill: Button Press Rules Based on Inspection Pair Relationship

**Rules:**
1. **K1 (AB):**
   - **Direct (AB exists):** Remove AB.
   - **Disconnected (no AB and no path between A and B):** Add AB.
   - **Indirect (path exists but no direct AB):** Remove a track connected to **A**.

2. **K2 (CD):**
   - **Direct (CD exists):** Remove CD.
   - **Disconnected (no CD and no path between C and D):** Add CD.
   - **Indirect (path exists but no direct CD):** Remove a track connected to **C**.

3. **K3 (BE):**
   - **Direct (BE exists):** Remove BE.
   - **Disconnected (no BE and no path between B and E):** Add BE.
   - **Indirect (path exists but no direct BE):** Remove a track connected to **B**.

**Application:**
- When a button is pressed, first determine the **relationship** (direct/indirect/disconnected) of its inspection pair (e.g., AB for K1).
- Apply the corresponding rule: **add/remove the inspection pair’s track** if direct/disconnected, or **remove a connected track** (to the first station in the pair) if indirect.

**Examples from Trajectories:**
- **H02 Step 1 (K3, BE):** BE exists (direct) → Remove BE.
- **H07 Step 3 (K1, AB):** No AB and no path (disconnected) → Add AB.
- **H01 Step 1 (K2, CD):** Indirect (C-D via A) → Remove AC (connected to C).

**Unresolved Cases:**
- Some steps (e.g., H03 Step 3) involve removing a track unrelated to the inspection pair, suggesting potential exceptions or additional rules not fully captured by the above. Further data may refine these edge cases.