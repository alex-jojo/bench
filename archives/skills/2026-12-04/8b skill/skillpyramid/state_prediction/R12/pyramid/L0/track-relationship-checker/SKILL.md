---
name: track-relationship-checker
description: |
  Determines station relationships (direct/indirect/disconnected) using track connectivity logic
---

### Skill: Track Relationship Checker

**Purpose**  
Evaluate the relationship between two stations (direct, indirect, or disconnected) based on the current track configuration.

**When to Use**  
- When assessing station connectivity before a button press  
- When determining the effect of track toggles on station relationships  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  

**Workflow**  
1. **Direct Check**: Verify if the direct track between the pair exists in the map.  
   - If present → **Direct**  
2. **Indirect Check**: If the direct track is absent, check if the stations are connected via other tracks (e.g., A–C–D–B for CD).  
   - If an indirect path exists → **Indirect**  
3. **Disconnected**: If no direct or indirect route exists → **Disconnected**  
[reuse skill: track-relationship-checker | when: connectivity evaluation | provides: relationship classification]

**Verification**  
- Confirm the classification matches the current map state and inspection pair.  
- Validate that indirect paths are evaluated through all possible intermediate stations.  

**Constraints / Guardrails**  
- Assumes tracks are undirected (AB = BA).  
- Does not account for button press effects—only evaluates the current map state.  
- Requires a complete and accurate map state for reliable classification.  

**Output**  
- "direct" if the track exists  
- "indirect" if connected via other tracks  
- "disconnected" if no route exists
