---
name: OD-od03-h11
description: |
  **Provisional Skill for Instance H11**
---

**Provisional Skill for Instance H11**  
- **Observation**: The order was placed on **Saturday** (f = true), and the correct promotion was **Free shipping**.  
- **Inferred Rule**: If the order day is **Saturday or Sunday** (f), the promotion is **Free shipping**, regardless of other factors (e.g., subtotal, brand, or membership).  
- **Untested Possibilities**: The promotion might also apply if the order includes a store-brand item (e), but this case confirms that **f alone** is sufficient.  
- **Evidence Rules Out**: The promotion does **not** depend on a prior order count (a), membership status (b), or subtotal (d) in this instance.  
- **Supporting Trajectory**: H11 (order_day = Saturday, submitted "Free shipping" correctly).  

**Guidance for Future Cases**:  
- **Apply "Free shipping"** if the order day is Saturday or Sunday (f = true).  
- **Alternative**: If e (store-brand item) is true, "Free shipping" may also apply, but this case confirms f is sufficient.  
- **Unresolved**: Whether e or f is prioritized in overlapping scenarios (e.g., both e and f true).
