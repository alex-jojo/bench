

### Skill: Toggle Assigned Pair Track Based on Pre-Press Relationship

**Rule:**  
When a button is pressed, it **toggles** the track between the assigned pair (from `inspection_pairs`) based on the **pre-press relationship** of that pair:  
- **Direct:** Remove the track (if present).  
- **Indirect/Disconnected:** Add the track (if absent).  

**Applicability:**  
This rule applies consistently across all trajectories where the assigned pair is directly connected (e.g., H03, H01, H06), and in cases where the pair is disconnected (e.g., H01, H06). However, **some trajectories (e.g., H05, H06)** show anomalies where the button press adds unrelated tracks (e.g., AD when pressing K3 for BE), suggesting potential exceptions or secondary effects not fully captured by the rule.

**Unresolved Cases:**  
- **H05 Step 1:** Pressing K3 (BE) when BE is direct should remove BE, but AD is added instead.  
- **H06 Step 2:** Pressing K3 (BE) when BE is direct adds AD, not BE.  
- **H01 Step 4:** Pressing K3 (BE) when BE is direct does not remove BE, but adds AD.  

**Supported by:**  
- H01, H03, H04, H06, H12, H13, H16, H19, H20 (consistent toggle for assigned pairs).  
- H05, H06, H12 (anomalies where unrelated tracks are added, possibly due to secondary logic or data inconsistencies).  

**Conclusion:**  
The primary rule is to toggle the assigned pair's track based on its pre-press relationship. However, some trajectories suggest additional, unresolved behavior where unrelated tracks are added, requiring further investigation.