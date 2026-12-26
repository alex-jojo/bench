

# Skill: Button Press Effects Based on Inspection Pair Relationships

## Application Procedure

1. **Classify the inspection pair's relationship** (direct, indirect, disconnected) before the button press.
2. **Apply the button-specific rule** based on the relationship and the button pressed.
3. **Handle unresolved cases** by noting that effects may vary or require further testing.

---

## Conditional Rules

### **K1 (AB)**
- **Direct (AB track exists):**
  - **Press K1** → **Remove AB** or **Add CE/AC** (untested in some cases; may depend on map state).
- **Disconnected (no path between A and B):**
  - **Press K1** → **Add AC/CE** (untested in some cases).
- **Indirect (A-B connected via other stations):**
  - **Unresolved:** Behavior untested in this trajectory.

### **K2 (CD)**
- **Direct (CD track exists):**
  - **Press K2** → **Remove CD**.
- **Disconnected (no path between C and D):**
  - **Press K2** → **Add BE** or **Remove AD** (if connected via A; untested in some cases).
- **Indirect (C-D connected via other stations):**
  - **Unresolved:** Behavior untested in this trajectory.

### **K3 (BE)**
- **Direct (BE track exists):**
  - **Press K3** → **Remove AB** (if B is connected to A) or **Remove BE**.
- **Disconnected (no path between B and E):**
  - **Press K3** → **Add DE** (untested in some cases).
- **Indirect (B-E connected via other stations):**
  - **Unresolved:** Behavior untested in this trajectory.

---

## Unresolved Cases

1. **K1 (AB):**
   - Pressing K1 may add tracks **not part of the AB pair** (e.g., CE, AC) when AB is direct or disconnected. This behavior is untested in some states (e.g., H01 step 4, H03 step 3).
   - No consistent rule for K1 when the pair is indirect.

2. **K2 (CD):**
   - Pressing K2 when CD is disconnected may add **BE** (H02 step 2) or remove **AD** (H15 step 1), depending on the map state. This inconsistency remains untested.

3. **K3 (BE):**
   - Pressing K3 when BE is disconnected may add **DE** (H02 step 1) or **BE** (H16 step 3). This suggests potential ambiguity in the rule.

4. **General Ambiguity:**
   - Buttons may affect **unrelated tracks** (e.g., K1 adds CE, K2 adds BE) even when the inspection pair is disconnected. These effects are not ruled out but remain untested in some trajectories.

---

## Notes

- **Consistent Rules:** K2 reliably removes CD when direct (confirmed in H01, H02, H16). K3 reliably toggles BE when direct (confirmed in H02, H16).
- **Unresolved Patterns:** The addition of unrelated tracks (e.g., DE for K3, CE for K1) when the pair is disconnected is untested but observed in multiple trajectories.
- **Edge Cases:** The same button may have different effects depending on the map state (e.g., K2 adds BE or removes AD when CD is disconnected). This requires further testing.

---

## Example

**Before:** K3 (BE), B and E are disconnected (no direct/indirect path).  
**Action:** Press K3.  
**Effect:** Add **DE** (connects E to D, creating an indirect path to B via D).  

**Before:** K2 (CD), C and D are disconnected (no path).  
**Action:** Press K2.  
**Effect:** Add **BE** (connects B to E, which is connected to D via DE; this creates an indirect path for C-D).  

**Before:** K1 (AB), A and B are direct (AB exists).  
**Action:** Press K1.  
**Effect:** Remove **AB** or add **CE/AC** (untested; depends on map state).  

--- 

**Final Note:** This skill reflects tested patterns and unresolved cases from multiple trajectories. Unresolved cases should be treated as unconfirmed and require further validation.