

```markdown
# Skill: Button Press Effects Based on Inspection Pair Relationship for Instance R05

## Application Procedure
1. **Classify the pre-press relationship** of the inspection pair (direct, indirect, disconnected).
2. **Apply the corresponding edit** based on the button and relationship:
   - For **K1 (AB)**:
     - **Disconnected**: Add **AB**.
     - **Indirect**: Remove a track connected to **A** (e.g., **AC**).
     - **Direct**: Add **DE** (note: some sources suggest removing **AB**, but this is unconfirmed).
   - For **K2 (CD)**:
     - **Direct**: Remove **CD**.
     - **Indirect**: Add **BC**.
     - **Disconnected**: Remove **AE** (unresolved; some trajectories show this, others suggest adding **CD** or **BC**).
   - For **K3 (BE)**:
     - **Disconnected**: Add a track connected to **E** (e.g., **CE**).
     - **Indirect**: Add **BE**.
     - **Direct**: Remove a track connected to **B** (e.g., **BD**).
3. **Note unresolved cases** and verify with additional data if the relationship is **indirect** (ambiguous edits) or **disconnected** (conflicting edits for K2).

---

## Conditional Rules

### K1 (AB)
- **Disconnected (no route between A and B)**: Add **AB**.
- **Indirect (connected via other stations)**: Remove a track connected to **A** (e.g., **AC**).
- **Direct (AB exists)**: Add **DE** (conflict: some sources suggest removing **AB**; this rule is based on majority evidence).

### K2 (CD)
- **Direct (CD exists)**: Remove **CD**.
- **Indirect (connected via other stations)**: Add **BC**.
- **Disconnected (no route between C and D)**: Remove **AE** (unresolved; some trajectories show this, others suggest adding **CD** or **BC**).

### K3 (BE)
- **Disconnected (no route between B and E)**: Add a track connected to **E** (e.g., **CE**).
- **Indirect (connected via other stations)**: Add **BE**.
- **Direct (BE exists)**: Remove a track connected to **B** (e.g., **BD**).

---

## Unresolved Cases
1. **K1 (AB)**: Direct relationship behavior is inconsistent (add **DE** vs. remove **AB**).
2. **K2 (CD)**: Disconnected relationship behavior is ambiguous (remove **AE** vs. add **CD** or **BC**).
3. **K3 (BE)**: Direct relationship behavior may vary (remove **BD** vs. remove **BE**).
4. **Indirect relationships** (for all buttons): The target track is not always the inspection pair's direct track; some edits target tracks on the indirect path (e.g., **AC**, **AE**, **BC**).

---

## Notes
- **Same action and relationship always select the same edit** (per problem constraints).
- **Indirect relationships** may involve removing a track on the indirect path (e.g., **AC** for K1, **AE** for K2).
- **Unresolved cases** require further testing to confirm or refine the rules.
- **Goal-dependent edits** (e.g., adding **BC**, **DE**) are observed in some trajectories but are not universally generalizable.
```