

# Synthesized Skill for Button Press Effects on Track Map

## **Application Procedure**
1. **Identify the inspection pair** for the pressed button (K1: AB, K2: CD, K3: BE).
2. **Determine the pre-press relationship** between the inspection pair:
   - **Direct**: A direct track exists between the pair.
   - **Indirect**: No direct track, but a path exists via other stations.
   - **Disconnected**: No path exists between the pair.
3. **Apply the rule** corresponding to the button and relationship (see **Rule Table** below).
4. **If the relationship is untested** (e.g., K2 with direct CD), treat as unresolved and avoid making assumptions.

---

## **Rule Table**

| Button | Inspection Pair | Pre-Press Relationship | Operation | Target Track | Evidence Sources |
|--------|------------------|------------------------|-----------|--------------|------------------|
| **K1** | AB               | Direct                 | Remove    | **AB**       | H15, H17, H19    |
| **K1** | AB               | Indirect               | Remove    | **BE**       | H03, H05, H08, H10, H12, H19 |
| **K1** | AB               | Disconnected           | Add       | **AC**       | H03, H05, H15, H19 |
| **K2** | CD               | Direct                 | Add       | **AE**       | H02, H12, H19    |
| **K2** | CD               | Indirect               | Add       | **CD**       | H08, H10, H12, H19, H20 |
| **K2** | CD               | Disconnected           | Remove    | **BD**       | H02, H04, H06, H12, H16 |
| **K3** | BE               | Direct                 | Remove    | **BE**       | H01, H12, H15, H17, H19 |
| **K3** | BE               | Indirect               | Remove    | **BC**       | H01, H04, H06, H16 |
| **K3** | BE               | Disconnected           | Add       | **DE**       | H03, H05, H12, H15, H19 |

---

## **Unresolved Cases**
1. **K2 (CD) when relationship is disconnected**:  
   - Some sources (H08, H20) suggest **adding CD**, while others (H02, H04) suggest **removing BD**. The exact target depends on map state or unobserved factors.

2. **K2 (CD) when relationship is direct**:  
   - Observed to **add AE** in H02, H12, H19, but no general rule confirms this behavior beyond isolated steps.

3. **K3 (BE) when relationship is indirect**:  
   - Conflicting edits: **BC** (H01, H04), **AD** (H19), or **other tracks** (H17). No consistent rule for indirect states.

4. **K1 (AB) when relationship is direct**:  
   - Some sources (H15, H17) suggest **removing AB**, while others (H01, H02) suggest **removing AD**. This discrepancy requires further validation.

---

## **Key Assumptions**
- **Target tracks** are chosen based on the inspection pair's stations and the existing indirect path (e.g., removing a track in the path for indirect relationships).
- **Direct relationships** trigger removal of the inspection pair's track (e.g., K1 removes AB, K3 removes BE).
- **Disconnected relationships** trigger adding a track to connect the pair (e.g., K1 adds AC, K3 adds DE).

---

## **Limitations**
- Rules for **K2 (CD)** in disconnected states and **K1 (AB)** in direct states are **inconsistent** across sources.
- **K3 (BE)** in indirect states may require **map-specific logic** (e.g., removing a track in the indirect path, but which one?).

---

## **Usage Notes**
- Use the **Rule Table** for confirmed scenarios.
- For **unresolved cases**, avoid making assumptions and consider the possibility of **context-dependent edits** (e.g., track availability, goal state).
- **Validate** rules with additional trajectories to resolve conflicts (e.g., K2's disconnected behavior).