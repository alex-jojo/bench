

**Skill for Promotion Selection:**

**Rule:**  
If the order includes a store-brand item (**e**) or is placed on Saturday (**f**), apply **CNY 20 off**.  
If the subtotal is ≥ CNY 200 (**d**) or the order is placed through the app (**c**), apply **CNY 20 off**.  
If the customer is a member (**b**) or it's the first order (**a**), apply **Double points**.  
Default: **No promotion**.

**Unresolved Alternatives:**  
- Conflicts arise when **e** or **f** (store-brand/Saturday) overlap with **d** (subtotal ≥200). For example, H04 (e and f true) triggers **CNY 20 off**, but H15 (f true) triggers **Free shipping**. This suggests **f** might map to **Free shipping** in some cases, but feedback indicates **CNY 20 off** in H04.  
- The role of **d** (subtotal ≥200) is ambiguous. It triggers **CNY 20 off** in H02 (incorrectly submitted as "No promotion"), but H15 (d false) also triggers **Free shipping**.  

**Guidance:**  
Prioritize conditions in this order: **e/f → d/c → b/a**. Use **CNY 20 off** for **e/f/d/c**, **Double points** for **b/a**, and **Free shipping** only if **e/f** and **d/c** are false. Verify overlaps with feedback.