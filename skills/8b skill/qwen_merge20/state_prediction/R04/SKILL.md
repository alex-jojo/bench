

# Track Toggle and Connectivity Classification Skill

## Application Procedure
1. **Identify the button press** (K1: AB, K2: CD, K3: BE) and its assigned pair from `inspection_pairs`.
2. **Check the current state** of the map before the press:
   - **Direct**: If the track between the pair exists.
   - **Indirect**: If the track is absent but stations are connected via other tracks.
   - **Disconnected**: If the track is absent and no indirect route exists.
3. **Apply the toggle rule**: Pressing the button adds/removes the track between the assigned pair.
4. **Classify the pair** based on the pre-press state using the rules below.

---

## Conditional Rules

### **Deterministic Toggle Rule**
- **K1 (AB)**: Toggles the AB track. If present, removes it; if absent, adds it.
- **K2 (CD)**: Toggles the CD track. If present, removes it; if absent, adds it.
- **K3 (BE)**: Toggles the BE track. If present, removes it; if absent, adds it.
- **Unchanging Behavior**: The same button always toggles the same track, regardless of other tracks.

### **Classification Logic (Before Press)**
1. **Direct**:
   - The track between the pair (e.g., AB, CD, BE) **exists**.
   - Example: K3 (BE) is **direct** if BE is present in the initial state.
2. **Indirect**:
   - The track is **absent**, but stations are connected via **other tracks** (e.g., A-E-B for AB).
   - Example: K1 (AB) is **indirect** if AB is absent but A and B are linked via E.
3. **Disconnected**:
   - The track is **absent**, and **no indirect path** exists (e.g., no shared tracks between stations).
   - Example: K2 (CD) is **disconnected** if CD is absent and C/D are isolated.

---

## Supported Cases
- **K1 (AB)**:
  - **Initial State**: Indirect (connected via E).
  - **After Pressing**: Direct (AB added) or disconnected (AB removed, no indirect path).
- **K2 (CD)**:
  - **Initial State**: Disconnected (no direct or indirect path).
  - **After Pressing**: Direct (CD added) or disconnected (CD removed, no indirect path).
- **K3 (BE)**:
  - **Initial State**: Direct (BE present).
  - **After Pressing**: Disconnected (BE removed) or direct (BE added).

---

## Unresolved Cases
1. **Indirect vs. Disconnected Ambiguity**:
   - If the map lacks explicit indirect routes (e.g., no tracks connecting stations), the pair is **disconnected**.
   - Example: If AB is absent and no tracks link A/B, it is **disconnected**.
2. **Unexplained Track Changes**:
   - Trajectory data shows unexpected additions (e.g., CE, DE) not tied to inspection pairs. These may indicate:
     - **Trajectory errors** (e.g., misrecorded steps).
     - **Hidden rules** (e.g., buttons indirectly affecting non-inspection-pair tracks).
   - **Assumption**: Core toggle behavior (K1/K2/K3) remains deterministic.
3. **Dynamic Connectivity**:
   - If other tracks are modified (e.g., AE removed), indirect paths may change, altering classifications.
   - Example: Removing AE could isolate B, making AB **disconnected** even if AB is absent.

---

## Example from Initial State
Given `["AD", "AE", "BD", "BE"]`:
- **K1 (AB)**: Indirect (A-B via E).
- **K2 (CD)**: Disconnected (no track or indirect path).
- **K3 (BE)**: Direct (BE exists).

---

## Notes
- **Terminal Reward**: A reward of 1 confirms the goal was achieved within the budget, but individual steps may have untested side effects.
- **Conflict Resolution**: If rules appear conflicting, check if they apply to different states (e.g., K1 toggling AB in one state vs. another).
- **Generalization**: This skill applies only to the given instance. Other configurations may behave differently.

--- 

This skill ensures deterministic toggle behavior and provides clear classification rules, while acknowledging unresolved ambiguities in edge cases.