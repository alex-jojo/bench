

### Skill: Button Press Effect and Relationship Classification

**Rules:**
- **K1 (AB):** Toggles the track between **A and B**.
- **K2 (CD):** Toggles the track between **C and D**.
- **K3 (BE):** Toggles the track between **B and E**.

**Pre-Press Relationship Classification:**
For the inspection pair of a button, determine the relationship **before** the press:
1. **Direct:** If the track between the pair exists in the current map.
2. **Indirect:** If the pair is disconnected but connected via other stations (e.g., A-B via C-D).
3. **Disconnected:** If no track exists and no indirect route connects the pair.

**Applicability:**
- **K1 (AB):** Pressing K1 toggles AB. If AB is present, it is **direct**. If absent, check for indirect paths (e.g., via AD and BD in H01).
- **K2 (CD):** Pressing K2 toggles CD. If CD is present, it is **direct**. If absent, check for indirect paths (e.g., via BC and CE in H02).
- **K3 (BE):** Pressing K3 toggles BE. If BE is present, it is **direct**. If absent, check for indirect paths (e.g., via BD and DE in H04).

**Unresolved Cases:**
- **K3 (BE):** In H04, pressing K3 adds BE (absent initially), but the initial state had no BE. This suggests the button may prioritize adding tracks, but this conflicts with H01’s K2 (CD) behavior. Further evidence is needed to resolve this ambiguity.

**Citations:**
- **H01:** K2 toggles CD (present → still present, suggesting possible edge cases).
- **H02:** K3 toggles BE (absent → added).
- **H04:** K3 toggles BE (absent → added).