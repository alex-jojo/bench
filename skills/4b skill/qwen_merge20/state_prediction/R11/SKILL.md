

```markdown
# Skill: Track Map Manipulation with Inspection Pairs

## Application Procedure
1. **Identify the inspection pair** for the button press (K1: AB, K2: CD, K3: BE).
2. **Classify the pair before the press** as direct, indirect, or disconnected based on the current track state:
   - **Direct**: Track exists between the pair.
   - **Indirect**: Track is absent, but stations are connected via other tracks.
   - **Disconnected**: No route connects the stations.
3. **Toggle the track** for the inspection pair:
   - If the track is present, remove it.
   - If the track is absent, add it.
4. **Update the track map** and reclassify the pair if necessary.
5. **Verify** that the action aligns with the inspection pair's expected effect. If anomalies occur (e.g., adding unrelated tracks), note them as unresolved cases.

---

## Conditional Rules

### **Toggle Rule**
- Pressing a button (K1, K2, K3) **toggles the presence** of the track between the two stations in its inspection pair.
  - Example: Pressing **K3 (BE)** adds/removes the track **BE** if it is not already present/absent.

### **Classification Rule**
- **Direct**: The track between the pair exists.
- **Indirect**: The track is absent, but the stations are connected via other tracks (e.g., B-A-C-E for BE).
- **Disconnected**: No route connects the stations.

### **Button Consistency**
- The same button and inspection pair **always select the same edit** (add/remove the track for the pair).
- **Exception**: Anomalies in the trajectory (e.g., K3 adding AE instead of BE) may indicate untested possibilities or data inconsistencies.

---

## Supported Cases

### **K1 (AB)**
- **Before**: Direct (AB exists).
- **After**: Remove AB (disconnected), then add AB (direct) if pressed again.
- **Example**: Step 2 in H01 removes AB, step 5 in H06 adds AB.

### **K2 (CD)**
- **Before**: Indirect (CD absent but connected via other tracks).
- **After**: Add CD (direct), then remove CD (indirect) if pressed again.
- **Example**: Step 1 in H01 adds CD, step 4 in H06 removes CD.

### **K3 (BE)**
- **Before**: Indirect (BE absent but connected via A/D).
- **After**: Add BE (direct), then remove BE (indirect) if pressed again.
- **Example**: Step 4 in H01 adds BE, step 6 in H06 adds BE again.

---

## Unresolved Cases

1. **K3 (BE) Anomalies**:
   - **Step 2 (H01)**: Pressing K3 adds AE instead of BE. This contradicts the inspection pair (BE) and suggests the button may affect unrelated tracks in certain states.
   - **Step 6 (H06)**: Pressing K3 adds AC instead of BE. This violates the "same button and relationship always select the same edit" rule.

2. **State-Dependent Effects**:
   - The button's action may depend on the current track configuration (e.g., removing CE in H02 or CD in H03). This is untested and requires further validation.

3. **Trajectory Inconsistencies**:
   - Some steps (e.g., H03, H05) show the button affecting tracks outside the inspection pair, indicating potential data errors or untested possibilities.

---

## Conclusion
The toggle rule holds for most steps, with the same button and inspection pair consistently adding/removing the track for the pair. However, anomalies in the trajectory (e.g., K3 adding AE instead of BE) suggest unresolved cases where the button's effect may vary. Future steps must validate whether the inspection pair always maps to the intended track or if additional rules govern the action. The classification of the pair before the press is determined by its current state, and the goal is achieved if the final track map matches the required configuration within the action budget.
```