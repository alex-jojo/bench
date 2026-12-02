

Based on the historical submissions, the promotion is determined by the first true condition in a specific order. The conditions and their corresponding promotions are as follows:

- **Double points** applies if the order is placed through the **App (c)**.
- **CNY 20 off** applies if the customer is a **Member (b)**.
- **Free shipping** applies if the order is placed on **Saturday/Sunday (f)**.
- **No promotion** is the default if none of the above conditions are met, though it also applies when the order includes a **store-brand item (e)**.

**Skill:**  
If the order is placed via the **App (c)**, apply **Double points**. If the customer is a **Member (b)**, apply **CNY 20 off**. If the order is placed on **Saturday/Sunday (f)**, apply **Free shipping**. Otherwise, default to **No promotion**.  

**Unresolved Alternatives:**  
- Conflicts arise when multiple conditions are true (e.g., a Member placing an order on Saturday). The order of checking conditions (e.g., c > b > f > e) is critical but not explicitly defined in the data.  
- The role of **store-brand items (e)** as a condition for "No promotion" remains ambiguous, as it overlaps with other promotions in some cases.  

**Guidance:**  
Prioritize checking conditions in the order: **App (c)** → **Member (b)** → **Saturday/Sunday (f)** → **store-brand item (e)**. Use "No promotion" as the default if none of these are met.