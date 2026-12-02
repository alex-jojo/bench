

### Skill: Toggle Track Based on Inspection Pair

**Rule:** Pressing a button toggles the track between the stations in its inspection pair. If the track exists, it is removed; if absent, it is added. This rule applies regardless of the connectivity state (direct, indirect, disconnected) of the pair, as the action is determined solely by the presence of the specific track in the inspection pair.

**Applicability:**  
- **K1 (AB):** Toggles the AB track.  
- **K2 (CD):** Toggles the CD track.  
- **K3 (BE):** Toggles the BE track.  

**Evidence:**  
- **H02:** Pressing K1 (AB) adds AB when absent (initially not present).  
- **H01:** Pressing K2 (CD) removes CD when present, then adds CD when absent (though the after-state in H01's second step appears inconsistent, suggesting potential misinterpretation or additional factors).  
- **H16:** Pressing K3 (BE) adds BE when absent, and pressing K2 (CD) removes CD when present.  

**Unresolved Cases:**  
- **H01 Step 2:** Pressing K2 (CD) when CD is absent results in BC being added instead of CD, contradicting the toggle rule. This may indicate an error in trajectory interpretation or an additional rule not captured by the inspection pair alone.  
- **H02 Step 2:** Pressing K2 (CD) when CD is absent adds BC instead of CD, suggesting a possible dependency on other factors (e.g., station connectivity) not explicitly tied to the inspection pair.  

**Conclusion:** The primary rule is to toggle the inspection pair's track. However, exceptions exist where other tracks are modified, indicating potential interactions or missing constraints in the skill. Further analysis of conflicting trajectories (e.g., H01, H02) is needed to refine the rule.