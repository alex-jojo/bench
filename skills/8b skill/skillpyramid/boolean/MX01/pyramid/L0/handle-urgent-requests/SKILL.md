---
name: handle-urgent-requests
description: |
  Determines priority for emails with explicit urgent requests or critical conditions requiring immediate action.
---

**Skill:**  
When evaluating email priority, follow this ordered logic:  
1. **f** (explicit urgent request) → **P0**  
2. **d** (deadline) → **P0**  
3. **c** (no workaround) → **P0**  
4. Default to **P3** if none apply  

**Observations:**  
- **f** (urgent request) directly triggers **P0** in all cases, overriding other conditions (e.g., deadlines or business impact).  
- **d** (deadline) and **c** (no workaround) are secondary triggers when **f** is absent.  
- Historical feedback confirms **P0** for urgent requests, even when other conditions like deadlines (d) or no workaround (c) are present.  

**Workflow:**  
1. Check if the email explicitly states urgency (f). If true → **P0**.  
2. If **f** is false, check for a stated deadline (d). If true → **P0**.  
3. If **d** is false, check if no workaround is available (c). If true → **P0**.  
4. If all are false, default to **P3**.  

**Verification:**  
- Confirm urgency (f) via phrases like "act immediately" or "urgent request."  
- Validate deadlines (d) through explicit timeframes.  
- Identify no workaround (c) if the email states "no alternative solutions."  

**Constraints:**  
- **f** takes precedence over all other conditions.  
- Avoid prioritizing **P0** for non-urgent emails unless **f**, **d**, or **c** is explicitly stated.  
- Ensure deadlines (d) and no workaround (c) are only used when **f** is absent.  

**Output:**  
- **P0** for urgent requests, deadlines, or no workaround scenarios.  
- **P3** as default for non-urgent, non-critical emails.
