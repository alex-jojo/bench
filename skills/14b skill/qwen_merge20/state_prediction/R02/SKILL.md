

# Skill: Toggle Assigned Track on Button Press

## Application Procedure

1. **Identify the Button Pressed** (K1, K2, or K3) and its assigned track pair:
   - **K1 (AB):** Toggle the **AB** track.
   - **K2 (CD):** Toggle the **CD** track.
   - **K3 (BE):** Toggle the **BE** track.

2. **Check the Presence of the Assigned Track** in the current map:
   - If the track is **present** (direct connection), **remove** it.
   - If the track is **absent** (indirect or disconnected), **add** it.

3. **Apply the Toggle**:
   - Pressing the button modifies the track between its assigned pair by **toggling** its presence (add if absent, remove if present).

4. **Ignore Other Tracks**:
   - Only the track between the assigned pair (AB, CD, BE) is affected. Other tracks remain unchanged unless explicitly stated in the trajectory (see Unresolved Cases).

---

## Conditional Rules

| Button | Assigned Track | Condition | Effect |
|--------|----------------|-----------|--------|
| K1     | AB             | AB is absent (indirect or disconnected) | Add AB (direct connection) |
| K1     | AB             | AB is present (direct) | Remove AB (indirect or disconnected) |
| K2     | CD             | CD is absent (indirect or disconnected) | Add CD (direct connection) |
| K2     | CD             | CD is present (direct) | Remove CD (indirect or disconnected) |
| K3     | BE             | BE is absent (indirect or disconnected) | Add BE (direct connection) |
| K3     | BE             | BE is present (direct) | Remove BE (indirect or disconnected) |

---

## Unresolved Cases

1. **K2 (CD) and K3 (BE) Deviations**:
   - **K2** may add **BC** (step 2, H01) or remove **AD** (step 1, H12) instead of toggling **CD**.
   - **K3** may add **DE** (step 1, H16) or remove **AE** (step 4, H17) instead of toggling **BE**.
   - These deviations suggest **untested edge cases** or **data inconsistencies**. The skill assumes the toggle rule applies, but these anomalies require further validation.

2. **K1 (AB) Unexplained Effects**:
   - **K1** may remove **CE** (step 1, H01) or add **CD** (step 5, H07) instead of toggling **AB**.
   - This may indicate **context-dependent behavior** or **errors in trajectory data**. The skill assumes K1 toggles AB, but these cases are unresolved.

3. **State-Dependent Behavior**:
   - The same button may have different effects depending on the current map state (e.g., presence of other tracks).
   - Example: **K2** removes **AD** (step 1, H12) when CD is absent, which conflicts with the toggle rule.

---

## Supported Rules

- **K1, K2, K3** consistently toggle their assigned tracks (AB, CD, BE) in most observed steps (e.g., H03, H04, H08, H13, H18, H20).
- **K1 (AB):** Steps 5–6 (H03), 4–8 (H08), 4 (H09), 5 (H13), 5 (H18).
- **K2 (CD):** Steps 1–4 (H03), 1–8 (H08), 3 (H09), 3 (H13), 6 (H18).
- **K3 (BE):** Steps 4–6 (H03), 2–6 (H08), 3–6 (H09), 1–4 (H13), 2–6 (H18).

---

## Notes

- **Classification Before Press**:
  - Use the relationship between stations (direct, indirect, disconnected) to determine the initial state of the assigned track.
  - Example: If **AB** is disconnected (no route between A and B), pressing **K1** adds **AB** (direct connection).

- **Unresolved Conflicts**:
  - Conflicts in steps like **H01 step 2**, **H07 step 4**, and **H12 step 1** remain unexplained. These may require additional trajectories or clarification.

- **Unverified Edge Cases**:
  - The skill assumes the toggle rule applies universally, but exceptions (e.g., K2 affecting BC or AD) are noted as unresolved.

---

## Conclusion

Pressing a button toggles the track between its assigned pair (AB, CD, BE) by adding it if absent or removing it if present. This rule is supported by most trajectories but contradicted in specific steps, indicating potential data inconsistencies or untested edge cases. Use this skill with the caveat that unresolved conflicts may require further testing.