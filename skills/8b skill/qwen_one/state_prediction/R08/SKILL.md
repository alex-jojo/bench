

### Skill: Button Effect and Relationship Classification

**Supported Rules:**
1. **Button Effect:** Each button toggles the presence of the track corresponding to its inspection pair.  
   - **K1 (AB):** Toggles the track between **A and B**.  
   - **K2 (CD):** Toggles the track between **C and D**.  
   - **K3 (BE):** Toggles the track between **B and E**.  
2. **Relationship Classification (before the press):**  
   - **Direct:** The inspection pair’s track exists.  
   - **Indirect:** The stations are connected via other tracks (e.g., paths through intermediate stations).  
   - **Disconnected:** No route connects the stations (track absent and no indirect path).  

**Applicability:**  
- **K1 (AB):** If the track AB exists before pressing, it is removed; if absent, added.  
- **K2 (CD):** If CD exists, removed; if absent, added.  
- **K3 (BE):** If BE exists, removed; if absent, added.  

**Unresolved Cases:**  
- **Indirect Path Ambiguity:** Some trajectories show indirect paths (e.g., A → C → B for AB) even when the direct track is absent. This requires checking for alternative routes, which may depend on the map’s state.  
- **Button Effect Conflicts:** In some cases, pressing a button alters tracks unrelated to the inspection pair (e.g., K1 adds CE in H01). This suggests potential edge cases where the button’s effect may indirectly influence other tracks, though the primary rule remains toggling the inspection pair’s track.  

**Example Trajectories:**  
- **H01:** Before K3 (BE), BE exists → **direct**. Pressing K3 removes BE.  
- **H08:** Before K3 (BE), BE is absent → **disconnected**. Pressing K3 adds BE.  
- **H05:** Before K1 (AB), AB is absent → **disconnected**. Pressing K1 adds AB.  

**Key Insight:**  
The button’s effect is deterministic (toggle the inspection pair’s track), but the relationship classification depends on the current map state. Always check for direct tracks first, then indirect paths, and finally disconnection.