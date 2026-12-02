

### Skill: Button Press Relationship Classification

**Rule 1 (Direct):**  
If the track between the pair (from `inspection_pairs`) exists in the current map, the relationship is **direct**.  
**Applicability:** Always applies when the track is explicitly present.  
**Example:** Trajectory H02 (K3: BE) before pressing: BE exists → direct.

**Rule 2 (Indirect):**  
If the track does not exist but there is a path through other stations, the relationship is **indirect**.  
**Applicability:** Applies when the pair is not directly connected but connected via intermediate stations.  
**Example:** Trajectory H01 (K1: AB) before pressing: AB absent, but A-E-B path exists → indirect.

**Rule 3 (Disconnected):**  
If the track does not exist and there is no path through other stations, the relationship is **disconnected**.  
**Applicability:** Applies when the pair is isolated from the rest of the network.  
**Example:** Trajectory H06 (K3: BE) before pressing: BE absent, E isolated → disconnected.

**Unresolved Cases:**  
- **Ambiguity in Path Detection:** Determining indirect paths requires analyzing the entire track map. For sparse maps (e.g., H06), this may require additional checks.  
- **Dynamic Track Changes:** The same button may toggle tracks in different states, affecting indirect connections.  

**Citations:**  
- H01: AB absent but A-E-B path → indirect.  
- H06: BE absent and E isolated → disconnected.  
- H04: CD absent but C-B-D path → indirect.  

This skill leverages the toggle behavior of buttons and the presence/absence of alternative paths to classify relationships before a press.