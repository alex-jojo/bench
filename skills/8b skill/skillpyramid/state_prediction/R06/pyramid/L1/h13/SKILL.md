---
name: state-prediction-r06-h13
description: |
  Skill: Button Press Effect on Track Relationships with Reuse
---

### Skill: Button Press Effect on Track Relationships

**Supported Rules:**
- **Button K2 (CD):** Toggles the presence of track CD. If CD is absent before pressing, it is added; if present, it is removed.
- **Relationship Classification (Pre-Press):**  
  - **Indirect:** Stations C and D are connected through other stations.  
  - **Direct:** Track CD is present.  
  - **Disconnected:** No route exists between C and D.  

**Applicability:**  
- For **K2 (CD)**, the button press always toggles the CD track. The pre-press relationship determines the edit:  
  - **Indirect → Direct:** Adds CD.  
  - **Direct → Indirect:** Removes CD.  

**Unresolved Case:**  
- In trajectory H13, pressing K2 in the first step results in tracks `["AD", "BE"]`, implying CD was removed. However, the initial tracks `["AC", "AD", "BE"]` do not include CD, suggesting a contradiction. This may indicate an error in the trajectory or an untested edge case where the button press affects other tracks indirectly.  

**Workflow:**  
1. [reuse skill: track-presence-connectivity-check | when: pre-press state evaluation | provides: relationship classification]  
   - Input: Current tracks and inspection pair "CD"  
   - Output: "direct", "indirect", or "disconnected"  
2. Based on the classification:  
   - If "direct": Button press removes CD  
   - If "indirect" or "disconnected": Button press adds CD  

**Verification:**  
- Confirm the classification matches the actual track state and connectivity  
- Validate against observed trajectory data (e.g., initial state of CD being absent and disconnected)  

**Constraints / Guardrails:**  
- Only evaluates the inspection pair's relationship, not other tracks  
- Assumes tracks are undirected (AB and BA are equivalent)  
- Does not account for button press effects, only pre-press state  

**Output:**  
- "direct": Track exists between stations  
- "indirect": No direct track, but connected via other tracks  
- "disconnected": No track or path exists between stations
