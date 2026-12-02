

### Skill: Track Connectivity Classification Based on Inspection Pair and Current Tracks

**Rule:**  
For an inspection pair (e.g., AB for K1), classify the relationship before the button press as:  
1. **Direct** if the track between the two stations is present.  
2. **Indirect** if the track is absent but the stations are connected via other tracks.  
3. **Disconnected** if the track is absent and no alternative path exists.  

**Applicability:**  
- **Direct:** The track between the stations (e.g., AB for K1) is explicitly present in the current map.  
- **Indirect:** The track is absent, but other tracks form a path (e.g., A–C–B for AB).  
- **Disconnected:** The track is absent, and no other path connects the stations (e.g., A and B are isolated).  

**Unresolved Cases:**  
- If multiple alternative paths exist (e.g., A–C–B and A–D–B), the classification remains **indirect**.  
- If the presence of other tracks depends on the state, further analysis of the map is required.  

**Examples from Trajectories:**  
- **H01 (K1: AB):** Before pressing, AB is absent but A–C–B exists → **Indirect**.  
- **H03 (K1: AB):** AB is absent, and no path connects A and B → **Disconnected**.  
- **H04 (K3: BE):** BE is absent but B–A–E exists → **Indirect**.  

This rule leverages the toggle effect of the button and the undirected nature of tracks to infer connectivity.