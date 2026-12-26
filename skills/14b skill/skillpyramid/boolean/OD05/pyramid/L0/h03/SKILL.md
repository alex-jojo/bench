---
name: OD-od05-h03
description: |
  **Skill:**
---

**Skill:**  
If the customer is a **Member** and the merchandise subtotal is **≥ CNY 200**, apply **"CNY 20 off"**.  

**Observations from H03:**  
- **b (Member)** and **d (subtotal ≥ 200)** are true, triggering "CNY 20 off" as the first applicable condition.  
- Other facts (e.g., store-brand item, order channel, order day) are irrelevant here because the first condition is met.  

**Unresolved Alternatives:**  
- The order of conditions could vary (e.g., if "store-brand item + weekend" were checked first, the result might differ).  
- No evidence rules out that other combinations (e.g., "Member + store-brand item") might also trigger "CNY 20 off" in other cases.  

**Instance-Specific Guidance:**  
Prioritize **b AND d** for "CNY 20 off" unless overridden by a higher-priority condition.
