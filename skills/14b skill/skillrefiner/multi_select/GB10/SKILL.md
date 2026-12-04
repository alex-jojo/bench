---
name: gb10-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

```

**Policy Rules:**
1. **Birthday-specific items:**  
   - Always include items **a (Tea)** and **b (Cookies)** when `birthday` is true.  
   - Include item **c (Birthday card)** **only when** `birthday` is true **and** `gift_wrap` is true.  

2. **Gift wrapping-specific items:**  
   - When `gift_wrap` is true, always pack **a (Tea)**, **b (Cookies)**, and **f (Extra cushioning pad)**.  
   - Include **e (Decorative ribbon)** if `gift_wrap` is true.  

3. **Guardrails:**  
   - **Never** include **y (Coaster)**.  
   - Verify explicit policy-based requirements before packing any item. Do not pack items with no reward evidence of necessity.  
   - Item **c (Birthday card)** is **only** required when both `birthday` is true **and** `gift_wrap` is true.  

```
