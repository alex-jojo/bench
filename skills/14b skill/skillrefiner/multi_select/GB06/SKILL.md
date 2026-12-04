---
name: gb06-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

```

**Packing Rules:**
1. **Core items for first-time orders:** When `first_order` is true, include items a (Tea), b (Cookies), and d (Tasting sample).  
2. **Conditional additions:**  
   - Include item e (Decorative ribbon) **if and only if** `gift_wrap` is true.  
   - Include item f (Extra cushioning pad) **if and only if** `courier` is true.  
3. **Birthday-specific item:** Include item c (Birthday card) **exclusively when** `birthday` is true.  
4. **Validation:** Explicitly verify attributes before adding any conditional item (e.g., confirm `gift_wrap=true` before including e, `courier=true` before including f, `birthday=true` before including c).  
5. **Exclusions:** Never include items not explicitly required by the above rules.  
```

