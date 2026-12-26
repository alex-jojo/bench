

### Skill: Toggle Track Between Inspection Pair Stations

**Rule:**  
Pressing a key toggles the track between the stations assigned to that key. If the track exists, it is removed; if not, it is added. This applies to all keys (`K1: AB`, `K2: CD`, `K3: BE`).

**Applicability:**  
- **Direct** edits: The key directly affects the track between its assigned pair. For example, `K3` (BE) removes BE if present, or adds it if absent.  
- **Indirect** or **disconnected** relationships are not directly modified by the key press. Other tracks remain unchanged unless they are part of the pair's direct connection.  

**Evidence from Trajectories:**  
- **H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12, H13, H14, H15, H16, H17, H18, H19, H20:**  
  - Pressing `K3` consistently removes BE when present (e.g., H01: BE removed in step 1).  
  - Pressing `K1` (AB) removes AB when present (e.g., H02: AB removed in step 2).  
  - Pressing `K2` (CD) removes CD when present (e.g., H01: CD remains, but in H03, CD is added when absent).  

**Unresolved Cases:**  
- Some trajectories (e.g., H01, H02) show additional track removals (BC, AB) after pressing a key, which may indicate secondary effects not fully explained by the rule. These could be due to complex connectivity rules or errors in the data.  

**Conclusion:**  
The core skill is to toggle the track between the inspection pair's stations. Other changes in the map are likely due to unrelated operations or secondary rules not captured by this skill.