

# Skill: Button Press Logic for Inspection Pairs

## Application Procedure

1. **Determine Pre-Press Relationship**:  
   For each inspection pair (K1: AB, K2: CD, K3: BE), assess the pre-press relationship (direct, indirect, disconnected) based on the current track map.  
   - **Direct**: Track exists between the pair (e.g., CD is present).  
   - **Indirect**: Stations are connected via other stations (e.g., C and D are connected via A).  
   - **Disconnected**: No track or indirect path exists between the pair.  

2. **Apply Button Edit**:  
   Based on the pre-press relationship, apply the following rules:  
   - **Direct**: Remove the track between the pair (e.g., remove CD if CD is present).  
   - **Disconnected**: Add the direct track between the pair (e.g., add CD if C and D are disconnected).  
   - **Indirect**: Add a track that connects the pair indirectly (e.g., add BC to connect C and D via B).  

3. **Resolve Conflicts**:  
   If the button's edit targets a track unrelated to the inspection pair (e.g., adding BC for K2 when CD is disconnected), prioritize the rule that the same button and relationship always select the same edit. If the trajectory shows conflicting actions, note this as an unresolved case.

---

## Conditional Rules

### **K1 (AB)**  
- **Direct**: Remove AB (if present).  
- **Disconnected**: Add AB (direct track).  
- **Indirect**: Add AB (if no direct track exists but stations are connected via other stations).  

### **K2 (CD)**  
- **Direct**: Remove CD (if present).  
- **Disconnected**: Add CD (direct track).  
- **Indirect**: Add a track that connects C and D via another station (e.g., BC, CE).  

### **K3 (BE)**  
- **Direct**: Remove BE (if present).  
- **Disconnected**: Add BE (direct track).  
- **Indirect**: Add a track that connects B and E via another station (e.g., DE, BC).  

---

## Unresolved Cases

1. **K2 (CD) in Step 2 (H02, H05)**:  
   - The trajectory shows BC is added instead of CD when CD is disconnected. This contradicts the rule that the same button and relationship always select the same edit. Possible explanations:  
     - The edit targets an indirect connection (e.g., BC) instead of the direct track (CD).  
     - The trajectory contains an error or untested possibility where the button's edit depends on the current map state.  

2. **K1 (AB) in Step 2 (H02, H05)**:  
   - The trajectory shows CE is removed instead of AB when AB is disconnected. This suggests the button may target unrelated tracks in certain states, though the rule prioritizes the inspection pair.  

3. **K3 (BE) in Step 1 (H06, H16)**:  
   - The trajectory shows DE is added instead of BE when BE is disconnected. This contradicts the rule that the same button and relationship always select the same edit.  

---

## Conclusion

The button edits are determined by the pre-press relationship of the inspection pair:  
- **Direct**: Remove the track.  
- **Disconnected**: Add the direct track.  
- **Indirect**: Add a track that connects the pair indirectly.  

While the majority of the trajectory aligns with these rules, some steps show conflicts where the button's edit targets unrelated tracks or deviates from the expected pattern. These anomalies may indicate errors in the trajectory or untested scenarios where the button's effect depends on the current map state. The skill emphasizes the core rules but acknowledges the need for further validation in edge cases.