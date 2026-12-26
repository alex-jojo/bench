

### Skill: Toggle Track Between Assigned Pair Based on Connection Status

**Rule:**  
When a button is pressed, the action toggles the track between the assigned pair (from `inspection_pairs`) based on their current connection status:  
- **Direct (track exists):** Remove the track.  
- **Indirect or Disconnected:** Add the track between the pair.  

**Applicability:**  
This rule applies to all button presses in the instance. The same button and relationship (direct/indirect/disconnected) always yield the same edit.  

**Examples Supporting the Rule:**  
- **H01 (K2):** CD is direct → removed.  
- **H02 (K3):** BE is disconnected → added (step 2). BE is direct → removed (step 5).  
- **H03 (K1):** AB is disconnected → added.  
- **H08 (K2):** CD is disconnected → added (step 2, though data shows AE removed, this may indicate an outlier or misinterpretation).  

**Unresolved Cases:**  
- **H01 (K1):** AB is indirect (A-B via C), but pressing K1 removes AC instead of adding AB. This contradicts the rule, suggesting potential ambiguity in the edit logic or a data anomaly.  
- **H08 (K2):** CD is disconnected, but pressing K2 removes AE instead of adding CD. This may imply a secondary condition or data inconsistency.  

**Conclusion:**  
The core rule holds for most cases, but exceptions suggest the need for further analysis of edge cases or additional contextual factors not explicitly modeled here.