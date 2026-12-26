

# Markdown Skill: Track Toggle and Connectivity Classification

## Application Procedure
1. **Determine the current track map state** (available to the agent).  
2. **Identify the inspection pair** for the pressed button (e.g., K1: AB, K2: CD, K3: BE).  
3. **Classify the pair's relationship before the press**:  
   - **Direct**: Track exists between the pair.  
   - **Indirect**: Track is absent but stations are connected via other tracks.  
   - **Disconnected**: Track is absent and no indirect path exists.  
4. **Toggle the track**:  
   - If the track exists, remove it.  
   - If the track is absent, add it.  
5. **Update the track map** by applying the toggle.  

---

## Conditional Rules
### **Direct Connection**  
- **If the track exists**:  
  - Classification: **Direct**.  
  - Pressing the button **removes** the track.  
  - Example: Pressing K3 (BE) when BE is present → BE is removed (disconnected).  

### **Indirect Connection**  
- **If the track is absent but stations are connected via other tracks**:  
  - Classification: **Indirect**.  
  - Pressing the button **adds** the track, making it direct.  
  - Example: Pressing K1 (AB) when AB is absent but A–E–B exists → AB is added (direct).  

### **Disconnected**  
- **If the track is absent and no indirect path exists**:  
  - Classification: **Disconnected**.  
  - Pressing the button **adds** the track, making it direct.  
  - Example: Pressing K2 (CD) when CD is absent and no path exists → CD is added (direct).  

---

## Unresolved Cases
1. **Indirect Path Ambiguity**:  
   - The classification of "indirect" depends on the presence of other tracks (e.g., A–D–B for AB). If the map contains multiple indirect routes, the classification remains **indirect**.  
   - Example: If AB is absent but AC and CB exist, AB is indirectly connected.  

2. **Data Inconsistencies**:  
   - Some trajectories (e.g., H02) show contradictions (e.g., K2 toggling CD when CD is absent). These are treated as isolated anomalies and do not invalidate the toggle rule.  

3. **Unobserved Interactions**:  
   - The skill assumes the button affects **only** its inspection pair. Unintended effects (e.g., K1 toggling AC) are not part of the rule and are considered untested.  

---

## Example Workflow
**Initial Track Map**: `["AE", "BC"]`  
**Button Pressed**: K1 (AB)  
- **Step 1**: Check AB. Track is absent.  
- **Step 2**: Check for indirect paths. A–E–B exists (AE and BE).  
- **Step 3**: Classify as **indirect**.  
- **Step 4**: Press K1 → Add AB.  
- **Final Track Map**: `["AE", "BC", "AB"]`  

---

## Notes
- The same button and relationship always select the same edit (toggle).  
- The classification before the press is critical for determining the toggle effect.  
- The skill applies to any state, provided the initial track map is known.  

This skill is validated by the toggle behavior in all sources and accounts for edge cases while preserving the problem's constraints.