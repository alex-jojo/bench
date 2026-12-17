

**Decision Policy:**  
1. **If the customer is a member (b) or has no prior orders (a), then the promotion is "Free shipping".**  
2. **If the order includes a store-brand item (e) or was placed via the app (c), then the promotion is "Double points".**  
3. **If the merchandise subtotal is at least CNY 200 (d) or the order was placed on Saturday/Sunday (f), then the promotion is "CNY 20 off".**  
**Default:** "No promotion" (if none of the above conditions are met).  

**Label Assignments:**  
- **Condition 1:** "Free shipping"  
- **Condition 2:** "Double points"  
- **Condition 3:** "CNY 20 off"  
- **Default:** "No promotion"  

**Rationale:**  
- **Condition 1** prioritizes membership (b) and first-time orders (a) for "Free shipping," aligning with bucket OD07-007 where membership triggered the correct label.  
- **Condition 2** links store-brand items (e) and app orders (c) to "Double points," resolving conflicts in bucket OD07-002 where "Double points" was incorrect when e or d were true.  
- **Condition 3** uses subtotal (d) and weekend orders (f) for "CNY 20 off," matching bucket OD07-005's correct label when d or e were true.  
- The **default** ensures "No promotion" applies when no conditions are met, as seen in bucket OD07-001.  

**Uncertainty:**  
- Membership status (b) and prior orders (a) are prioritized in Condition 1, but their interaction with other conditions (e.g., d or f) may require further validation.  
- App orders (c) and weekend orders (f) are combined in Condition 3, which could override other conditions, but this aligns with bucket OD07-004's "Free shipping" override.  
- All six facts (a, b, c, d, e, f) are used exactly once, satisfying the task structure.