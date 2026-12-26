

### Skill: **Promotion Selection Based on Membership, Order Channel, and Subtotal**

**Guidance:**  
- **Condition 1:** If the customer is a **Member** (`b`) and the order is placed via the **App** (`c`) and the **merchandise subtotal is at least CNY 200** (`d`), apply **"Free shipping"**.  
- **Condition 2:** If the customer is a **Member** (`b`) and the order is their **first order** (`a`) or the **subtotal is at least CNY 200** (`d`), apply **"CNY 20 off"**.  
- **Condition 3:** If the order includes a **store-brand item** (`e`) and was placed on a **Saturday or Sunday** (`f`), apply **"Double points"**.  
- **Default:** If none of the above conditions are met, apply **"No promotion"**.  

**Unresolved Alternatives:**  
- The exact interaction between `e` (store-brand item) and `f` (weekend) for **"Double points"** may not be fully confirmed due to conflicting cases (e.g., H03).  
- The role of `a` (first order) in **"CNY 20 off"** is clear, but `d` (subtotal) may overlap with other conditions.  

**Supporting Trajectories:**  
- **H01, H02, H04, H11, H13, H16** confirm `b` (member) and `d` (subtotal) or `a` (first order) trigger **"CNY 20 off"**.  
- **H17** confirms `e` (store-brand item) and `f` (weekend) trigger **"Double points"**.  
- **H15** confirms `d` (subtotal) and `c` (app) with no `e` (store-brand) trigger **"Free shipping"**.  

**Caveat:**  
- The rule for **"Free shipping"** may require excluding store-brand items (`e`), but this is not explicitly tested in all cases.  
- The default **"No promotion"** applies when no conditions are met, as in **H12** (Regular customer, no `a` or `d`).