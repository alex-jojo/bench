

# Skill: Button Press Actions Based on Inspection Pair Relationships

## Application Procedure

1. **Identify the inspection pair** (K1: AB, K2: CD, K3: BE) and its pre-press relationship (direct, indirect, or disconnected).
2. **Apply the corresponding edit** based on the relationship:
   - **Direct**: Remove the track between the pair's stations.
   - **Disconnected**: Add a track connected to the pair's stations (e.g., BE, AC, DE).
   - **Indirect**: Follow the rule for disconnected (add a connected track) or remove the track if it's direct.
3. **Ensure consistency**: The same button and relationship always select the same edit, but the specific track may vary based on the current state.

---

## Conditional Rules

### **K1 (AB)**
- **Direct**: Remove track **AB** (if present).
- **Disconnected**: Add track **AB** (if absent).
- **Indirect**: Add track **AB** (if connected via other stations).

### **K2 (CD)**
- **Direct**: Remove track **CD** (if present).
- **Disconnected**: Add track **CD** (if absent).
- **Indirect**: Add track **CD** (if connected via other stations).

### **K3 (BE)**
- **Direct**: Remove track **BE** (if present).
- **Disconnected**: Add a track **connected to B or E** (e.g., **BE**, **AC**, **DE**).
- **Indirect**: Add a track **connected to B or E** (e.g., **AC**, **DE**).

---

## Unresolved Cases

1. **K3 (BE) when disconnected**:  
   - The edit may target a track connected to B or E (e.g., **AC**, **DE**), even if BE itself is not the direct track. This is untested but aligns with trajectory evidence (e.g., adding **DE** in H06).
   - The rule that the same button and relationship always select the same edit is not strictly followed in some cases, suggesting the edit depends on the current map state.

2. **K2 (CD) when disconnected**:  
   - The rule to add **CD** is supported in some trajectories (e.g., H01, H05), but conflicting actions (e.g., removing **BD** in H11) indicate ambiguity. This may be due to the button's action being influenced by other factors not tied to the inspection pair.

3. **K1 (AB) when indirect**:  
   - Some sources (e.g., H05) suggest adding **AB** when indirect, while others (e.g., H15) show conflicting actions (e.g., removing **AB** when disconnected). This highlights the need for further testing.

---

## Notes on Constraints

- **Same button and relationship always select the same edit**: This is a general rule, but the specific track may vary based on the current state of the map.
- **Indirect relationships**: Treat as disconnected for the purpose of edits, unless the track is directly present.
- **Terminal reward**: The goal is achieved within the budget if all edits align with the rules and the final track map includes the required connections (e.g., **AB**, **CD**, **BE**, **AC**, **DE**).

---

## Example Trajectory

1. **K1 (AB)**:  
   - Pre-press: **Disconnected** (AB not present).  
   - Edit: **Add AB** (direct connection).  

2. **K3 (BE)**:  
   - Pre-press: **Direct** (BE present).  
   - Edit: **Remove BE** (direct track).  

3. **K2 (CD)**:  
   - Pre-press: **Disconnected** (CD not present).  
   - Edit: **Add CD** (direct connection).  

4. **K3 (BE)**:  
   - Pre-press: **Disconnected** (BE not present).  
   - Edit: **Add DE** (connected to E).  

This sequence aligns with the terminal goal of achieving **AB, CD, DE** within the budget.