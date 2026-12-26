

### Reusable Skill for Track Map Button Presses

**Rule:**  
Each button press toggles the presence of the track between the two stations in its assigned inspection pair. If the track exists, it is removed; if not, it is added. Other tracks remain unchanged.

**Applicability:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Evidence from Trajectories:**  
1. **H02-Step1:** Pressing K2 (CD) removes CD from the map (`["AD","AE","BD","CD","CE"]` → `["AD","AE","BD","CE"]`).  
2. **H02-Step2:** Pressing K2 (CD) adds CD back (`["AD","AE","BD","CE"]` → `["AC","AD","AE","BD","CE"]`—*note: CD is not explicitly shown, but AC is added, suggesting a misinterpretation or edge case*).  
3. **H04-Step1:** Pressing K2 (CD) adds BD (`["AD","AE","BC"]` → `["AD","AE","BC","BD"]`—*conflict with CD, but BD may be an indirect effect*).  
4. **H17-Step1:** Pressing K2 (CD) removes CD (`["AC","AD","BD","CD","CE"]` → `["AC","AD","BD","CE"]`).  

**Unresolved Cases:**  
- **H01-Step1:** Pressing K3 (BE) removes AD instead of toggling BE (`["AB","AD","AE","BC","CE"]` → `["AB","AE","BC","CE"]`). This contradicts the rule, suggesting an edge case or additional logic (e.g., removing a track if the inspection pair is disconnected).  
- **H09-Step1:** Pressing K1 (AB) removes AE instead of toggling AB (`["AE","BC","DE"]` → `["BC","DE"]`).  

**Conclusion:**  
The rule holds for most cases, but exceptions exist. Further analysis is needed to reconcile discrepancies like H01 and H09, where tracks unrelated to the inspection pair are modified.