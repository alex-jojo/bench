---
name: OD-od07-h18
description: |
  **Skill:**
---

**Skill:**  
If the customer is a "Member" (b) and the merchandise subtotal is at least CNY 200 (d), then the promotion is **"Free shipping"**.  

**Observations:**  
- The customer is a "Member" (b = true).  
- The merchandise subtotal is CNY 218 (d = true).  
- These two facts satisfy the first condition (b AND d), leading to "Free shipping".  

**Unresolved Alternatives:**  
- The second condition (e: store-brand item) could have triggered "CNY 20 off", but the first condition was met first.  
- The third condition (f: order on weekend) is false, so it is not applicable.  

**Instance-Specific Guidance:**  
Check if the customer is a member and the subtotal meets the threshold before applying other promotions. If both are true, "Free shipping" is the correct label.  

**Note:** This conclusion is based on the given order and feedback. Other combinations (e.g., e or f) could apply in different scenarios.
