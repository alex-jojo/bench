

### Skill: Toggle Track Based on Station Relationship

**Rule:**  
Pressing a button toggles the track between the assigned pair (from `inspection_pairs`) based on the pre-press relationship between the two stations:  
- **Direct:** If the two stations are directly connected (track exists), the button **removes** the track.  
- **Indirect/Disconnected:** If the stations are not directly connected (even if indirectly connected), the button **adds** the track between them.  

**Applicability:**  
This rule applies to all buttons (`K1`, `K2`, `K3`) and is consistent across trajectories. For example:  
- **H01** (K2: CD): CD was direct → removed.  
- **H09** (K3: BE): B and E were disconnected → added BE (though the after-state shows DE, this may indicate a secondary effect or typo).  
- **H15** (K1: AB): A and B were disconnected → added AB (but after-state shows AC, suggesting potential ambiguity).  

**Unresolved Cases:**  
- Some trajectories (e.g., **H03**, **H09**) show additions of tracks not matching the inspection pair (e.g., AC instead of AB), which may indicate secondary effects or data inconsistencies.  
- **H05** and **H06** show additions/removals of tracks unrelated to the inspection pair, possibly due to overlapping actions or errors.  

**Counterexamples:**  
- **H03** (K1: AB): A and B were disconnected, but the after-state added AC instead of AB.  
- **H09** (K3: BE): B and E were disconnected, but the after-state added DE instead of BE.  

**Conclusion:**  
The core rule holds for most cases, but exceptions suggest the possibility of secondary effects or data anomalies. Prioritize the direct/indirect toggle for the inspection pair’s track unless contradicted by explicit evidence.