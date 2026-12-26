

### Skill: Promotion Application Logic

**Rule:**  
Evaluate the following conditions in order:  
1. **If** the customer is a *Member* (b), the merchandise subtotal is at least CNY 200 (d), and the order includes a store-brand item (e), **apply "CNY 20 off"**.  
2. **Else if** the order is the customer's first (a), the subtotal is at least CNY 200 (d), and the order was placed on a weekend (f), **apply "Free shipping"**.  
3. **Else if** the order was placed through the app (c), **apply "Double points"**.  
4. **Otherwise**, apply **"No promotion"**.  

**Supporting Trajectories:**  
- **H03, H13, H18:** Confirm "CNY 20 off" when b, d, and e are true.  
- **H05, H18:** Confirm "Free shipping" when a, d, and f are true.  
- **H06, H11, H12:** Confirm "Double points" when c is true and no higher-priority condition applies.  
- **H02, H04, H19:** Confirm "No promotion" when none of the conditions are met.  

**Unresolved Alternatives:**  
- **H12** (App, b, d, e, f false) and **H20** (App, b, d, e, f true) both submitted "Double points" but H12 was correct while H20 was not. This suggests the rule might not fully account for overlapping conditions (e.g., when b, d, e are true, "CNY 20 off" should override "Double points" even if c is true). Further data would clarify this edge case.