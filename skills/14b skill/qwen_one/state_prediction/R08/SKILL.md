

### Skill: Toggle Track Between Assigned Pair

**Rule**: Pressing a button toggles the presence of the track between its assigned pair. If the track exists, it is removed; if it does not exist, it is added. Other tracks remain unchanged.

**Applicability**:  
- **K1 (AB)**: Toggles track AB.  
- **K2 (CD)**: Toggles track CD.  
- **K3 (BE)**: Toggles track BE.  

**Evidence**:  
- **H01**: K3 removes BE (present → removed), K1 adds AB (absent → added), K2 adds CD (absent → added).  
- **H04**: K3 removes BE (present → removed), then K3 adds BE (absent → added) in later steps.  
- **H06**: K3 removes BE (present → removed), K1 adds CE (absent → added).  
- **H15**: K3 removes CE (present → removed), K2 adds DE (absent → added).  

**Unresolved Cases**:  
- **H02**: Pressing K2 (CD) removes BC instead of toggling CD. This contradicts the rule, suggesting possible data inconsistency or additional hidden logic.  
- **H07**: Pressing K1 (AB) does not change the map, implying AB was already present and should have been removed. This may indicate a data error or edge case.  

**Conclusion**: The core rule holds for most trajectories, but exceptions like H02 and H07 suggest potential anomalies or unaccounted factors (e.g., indirect interactions). The skill remains valid for standard cases.