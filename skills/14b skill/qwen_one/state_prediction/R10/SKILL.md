

### Skill: Toggle Track Between Inspection Pair Stations

**Rule:**  
Each button press toggles the presence of the track between the two stations in its assigned inspection pair. If the track is present, it is removed; if absent, it is added. All other tracks remain unchanged.

**Applicability:**  
- **Direct:** If the inspection pair's track exists in the map before the press, pressing the button removes it (changing the relationship to disconnected).  
- **Indirect/Disconnected:** If the inspection pair's track is absent, pressing the button adds it (changing the relationship to direct).  

**Evidence from Trajectories:**  
- **H01:** Pressing K3 (BE) adds BE (direct) when it was disconnected before.  
- **H02:** Pressing K1 (AB) adds AB (direct) when it was disconnected.  
- **H06:** Pressing K3 (BE) removes BE (disconnected) when it was direct.  
- **H03:** Pressing K3 (BE) adds BE (direct) when it was disconnected.  

**Unresolved Cases:**  
- Some trajectories (e.g., H01, H03) show unexpected track removals (e.g., AD in H01), which may indicate errors in the provided data or additional hidden rules. However, the majority of cases align with the toggle rule.  

**Action:**  
For any button press, check the current state of the inspection pair's track. If present, remove it; if absent, add it. Classify the pair as *direct* if the track exists, *indirect* if connected via other stations, or *disconnected* otherwise.  

**Example:**  
- **Before:** Tracks = [AD, AE, CD, CE, DE], K3 (BE) is disconnected → Press K3 → Add BE → Tracks = [AD, AE, BE, CD, CE, DE].  
- **Before:** Tracks = [AB, AE, BE, DE], K3 (BE) is direct → Press K3 → Remove BE → Tracks = [AB, AE, DE].  

**Note:** Conflicting examples (e.g., H01's AD removal) suggest potential data inconsistencies or unobserved rules. The toggle rule is supported by the majority of trajectories.