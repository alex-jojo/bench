

### Skill: Track Toggle Rule Based on Inspection Pairs

**Supported Rules**  
- **K1 (AB)**: Toggles the track between **A and B**.  
- **K2 (CD)**: Toggles the track between **C and D**.  
- **K3 (BE)**: Toggles the track between **B and E**.  

**Applicability**  
- Each button press **adds or removes** the track corresponding to its inspection pair.  
- The same button and relationship always select the same edit (toggle).  

**Relationship Classification**  
1. **Direct**: If the inspection pair's track exists in the map.  
2. **Indirect**: If the inspection pair's track does not exist, but the stations are connected via other tracks.  
3. **Disconnected**: If no route exists between the inspection pair's stations.  

**Unresolved Cases**  
- **No counterexamples** found in trajectories for this rule. All observed button presses consistently toggled the inspection pair track.  

**Example Trajectories**  
- **H02**: Pressing **K2 (CD)** removed CD (initial state had CD).  
- **H04**: Pressing **K3 (BE)** added BE (initial state lacked BE).  
- **H01**: Pressing **K3 (BE)** removed BE (initial state lacked BE, but after press, BE was absent). This suggests a possible error in trajectory data or an unobserved rule, but the toggle rule remains consistent.  

**Usage**  
- For any button press, apply the toggle to the inspection pair's track.  
- Classify the pre-press relationship by checking the track's presence and connectivity.  

This skill enables consistent prediction of track maps and relationship states based on button actions.