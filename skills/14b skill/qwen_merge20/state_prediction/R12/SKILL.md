

```markdown
# Skill: Predict Track Map Edits Based on Inspection Pair Relationship

## **Application Procedure**
1. **Determine the pre-press relationship** of the inspection pair (AB for K1, CD for K2, BE for K3) using the current track map.
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: No direct track, but a path exists via other stations.
   - **Disconnected**: No path exists between the pair.
2. **Apply the button-specific rule** based on the relationship:
   - **K1 (AB)**:
     - **Direct (AB exists)**: Remove **AB** (or **BE** in some cases, e.g., H01 Step 6).
     - **Indirect (AB connected via E)**: Add **AB** (H01 Step 5, H04 Step 6, H14 Step 2).
     - **Disconnected (no AB path)**: Add **AE** (H01 Step 2, H04 Step 1, H14 Step 1).
   - **K2 (CD)**:
     - **Direct (CD exists)**: Remove **CD** (H01 Step 3, H02 Step 2, H04 Step 3).
     - **Disconnected (no CD path)**: Add **CD** (H01 Step 1, H02 Step 4, H04 Step 7).
     - **Indirect (CD connected via other stations)**: Remove **AC** (H01 Step 7) or **AC**/other tracks (H12 Step 3, H17 Step 2).
   - **K3 (BE)**:
     - **Direct (BE exists)**: Add **AD** (H01 Step 4, H02 Step 1, H14 Step 2).
     - **Disconnected (no BE path)**: Add **BD** (H01 Step 5, H02 Step 5, H14 Step 6).
     - **Indirect (BE connected via D or other stations)**: Remove **CE** (H01 Step 5, H05 Step 3, H14 Step 8) or **BD** (H09 Step 4, H10 Step 4).

3. **Apply the edit** to the track map, preserving all other tracks.

---

## **Conditional Rules and Unresolved Cases**
### **K1 (AB)**
- **Direct → Remove AB**: Confirmed in H01 Step 6, H06 Step 3, H14 Step 5.
- **Indirect → Add AB**: Confirmed in H04 Step 6, H09 Step 6, H14 Step 2.
- **Disconnected → Add AE**: Confirmed in H01 Step 2, H04 Step 1, H14 Step 1.
- **Unresolved**: 
  - When AB is indirect but connected via a path other than E (e.g., A-C-B), target track may vary (H17 Step 2).
  - When AB is direct, K1 may remove **BE** (H01 Step 6) or **CE** (H18 Step 4) instead of AB.

### **K2 (CD)**
- **Direct → Remove CD**: Confirmed in H01 Step 3, H02 Step 2, H04 Step 3.
- **Disconnected → Add CD**: Confirmed in H01 Step 1, H02 Step 4, H04 Step 7.
- **Indirect → Remove AC** (H01 Step 7) or **AC**/other tracks (H12 Step 3, H17 Step 2).
- **Unresolved**:
  - When CD is indirect, the target track (e.g., AC, AD) may depend on the map state (H17 Step 2).

### **K3 (BE)**
- **Direct → Add AD**: Confirmed in H01 Step 4, H02 Step 1, H14 Step 2.
- **Disconnected → Add BD**: Confirmed in H01 Step 5, H02 Step 5, H14 Step 6.
- **Indirect → Remove CE** (H01 Step 5, H05 Step 3, H14 Step 8) or **BD** (H09 Step 4, H10 Step 4).
- **Unresolved**:
  - When BE is indirect, the target track (e.g., CE, BD) may vary based on the indirect path (H09 Step 4 vs. H05 Step 3).
  - When BE is direct, K3 may add **AD** (H01 Step 4) or **remove BE** (H18 Step 3) instead.

---

## **Key Notes**
- **Rule Consistency**: The same button and relationship always yield the same edit in confirmed cases (e.g., K2 removing CD when direct in H01 Step 3 and H04 Step 3).
- **Exceptions**: Some actions (e.g., K1 adding AE instead of AB when disconnected) are context-dependent and may not align with general rules.
- **Target Track Ambiguity**: For K3, the target track (e.g., AD, BD, CE) may depend on the map state or indirect path, not just the inspection pair's relationship.
- **Failed Submissions**: Cases like H03 (K1 adding AE but failing to reach the goal) suggest that edits may not always align with the goal, but the rules remain based on observed behavior.

---

## **Example**
If **K3 (BE)** is pressed when **BE is disconnected**:
- **Action**: Add **BD**.
- **Result**: BD is added, connecting B to D (which is connected to E via other tracks, indirectly linking B and E).

If **K2 (CD)** is pressed when **CD is indirect** (e.g., connected via A):
- **Action**: Remove **AC** (as in H01 Step 7).
- **Result**: AC is removed, potentially disrupting the indirect path between C and D.
```