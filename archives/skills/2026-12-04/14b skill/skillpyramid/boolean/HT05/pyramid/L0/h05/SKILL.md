---
name: HT-ht05-h05
description: |
  **Skill for Instance H05**
---

**Skill for Instance H05**  
If the lead guest arrives by train (high-speed or conventional) **AND** the stay includes at least three consecutive nights, select **Hechuan Hotel**. This is supported by trajectory H05, where both conditions (b = true for high-speed train, c = true for three nights) apply. Other options are ruled out:  
- **Yunbo Hotel** would require conditions involving first-time visit (e) and group size (f), which are not prioritized here.  
- **Qinglan Hotel** depends on late-night arrival (d = false in this case).  
- **Songting Hotel** is the default if none of the above conditions are met.  

**Unresolved Alternatives**: The exact ordering of conditions and their mappings to labels remain ambiguous without explicit rules. This example confirms the heuristic for Hechuan Hotel but does not rule out other potential condition-label mappings in future cases.
