---
name: OD-od03-h20
description: |
  **Skill for Instance H20**
---

**Skill for Instance H20**  
When an order has a merchandise subtotal of at least CNY 200 **and** includes a store-brand item, the promotion applied is **"CNY 20 off"**, not "Free shipping". This overrides weekend-based promotions (e.g., Saturday order) because the condition combining **d (subtotal ≥ 200)** and **e (store-brand item)** is evaluated first.  

**Supporting Trajectory ID:** H20 (submission of "Free shipping" was incorrect).  

**Unresolved Alternatives:**  
- The exact priority of conditions (e.g., whether "weekend" or "subtotal + store-brand" takes precedence) is not fully confirmed, but this trajectory rules out "Free shipping" as the correct label here.  
- Other combinations (e.g., "CNY 20 off" based on membership or app usage) remain untested.  

**Future Guidance:**  
If an order meets **d (subtotal ≥ 200)** and **e (store-brand item)**, apply **"CNY 20 off"** before considering other conditions.
