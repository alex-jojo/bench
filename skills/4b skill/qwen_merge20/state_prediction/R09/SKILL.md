

# Skill: Button Press Actions Based on Inspection Pair Relationships

## Application Procedure

1. **Identify the inspection pair** (K1: AB, K2: CD, K3: BE) and determine its **pre-press relationship** (direct, indirect, disconnected) before the button press.
2. **Apply the corresponding rule** for the button based on the inspection pair's relationship:
   - **K1 (AB)**: 
     - If **disconnected**, add track **AB**.
     - If **direct**, remove track **AB**.
   - **K2 (CD)**: 
     - If **direct**, remove track **CD**.
     - If **disconnected**, add track **CD** (or a track that connects C/D indirectly, e.g., BD or AC).
   - **K3 (BE)**: 
     - If **disconnected**, add track **BE**.
     - If **direct**, remove track **BE**.
3. **Apply the edit** to the identified track (or a track connected to the inspection pair) as per the rule. The same button and relationship always select the same edit, but the target track may vary based on the map's state.

---

## Conditional Rules

### K1 (AB)
- **If the inspection pair (AB) is disconnected**:
  - **Edit**: Add track **AB** to connect A and B.
- **If the inspection pair (AB) is direct**:
  - **Edit**: Remove track **AB** to disconnect A and B.

### K2 (CD)
- **If the inspection pair (CD) is direct**:
  - **Edit**: Remove track **CD** to disconnect C and D.
- **If the inspection pair (CD) is disconnected**:
  - **Edit**: Add track **CD** to connect C and D. If **CD is indirectly connected**, add a track that connects C/D indirectly (e.g., BD or AC).

### K3 (BE)
- **If the inspection pair (BE) is disconnected**:
  - **Edit**: Add track **BE** to connect B and E.
- **If the inspection pair (BE) is direct**:
  - **Edit**: Remove track **BE** to disconnect B and E.

---

## Unresolved Cases

1. **K3 (BE)**: 
   - In some cases, the edit may target tracks unrelated to the inspection pair (e.g., removing AD when BE is disconnected). This suggests the action may depend on the map's broader state beyond the inspection pair.
   - The rule that the same button and relationship always select the same edit may not hold in all scenarios, especially when the map state is complex.

2. **K2 (CD)**: 
   - When the inspection pair is disconnected, the edit may involve adding a track that connects C/D indirectly (e.g., BD or AC) instead of directly adding CD. This could be due to the need to achieve a specific goal state or map configuration.

3. **K1 (AB)**: 
   - When the inspection pair is direct, the edit may involve removing a track connected to A or B (e.g., AE or AD), even if it is not part of the inspection pair. This could be due to the need to isolate the pair or achieve a different goal.

---

## Evidence from Trajectories

- **K1 (AB)**: 
  - When disconnected, AB is added (e.g., step 5 in H09). 
  - When direct, AB is removed (e.g., step 1 in H02).
- **K2 (CD)**: 
  - When direct, CD is removed (e.g., step 1 in H02). 
  - When disconnected, CD is added or a track like BD is added (e.g., step 2 in H01, step 3 in H04).
- **K3 (BE)**: 
  - When disconnected, BE is added (e.g., step 3 in H01, step 4 in H07). 
  - When direct, BE is removed (e.g., step 6 in H07, step 5 in H15).

---

## Conclusion

The button actions are determined by the pre-press relationship of the inspection pair. K1, K2, and K3 follow consistent rules for direct and disconnected pairs, but there are unresolved cases where the edit may target tracks unrelated to the inspection pair. These exceptions may be due to the map's state or the need to achieve a specific goal. The same button and relationship always select the same edit, but the target track may vary based on the map's configuration.