---
name: gb12-policy
description: Complete gift-box packing tasks using the instance policy.
---
# Gift-box packing

## Applicability rules

Use the instance's recorded evidence.

## Procedure

Read the current task, apply the policy, and use the available tools to finish.

**Packing Rules:**
1. **Member-specific items:** If `member=true`, always include items a (Tea), b (Cookies), and d (Tasting sample).
2. **Occasion-specific items:** Include item c (Birthday card) if `birthday=true`.
3. **Gift wrap dependency:** Add item e (Decorative ribbon) **only if** `gift_wrap=true`.
4. **Courier dependency:** Add item f (Extra cushioning pad) **only if** `courier=true`.
5. **First-order adjustments:** If `first_order=true`, include items a (Tea) and b (Cookies). Additionally:
   - Include e (Decorative ribbon) **only if** `gift_wrap=true`.
   - Include c (Birthday card) **only if** `birthday=true`.
6. **Exclusions:** Never include item y (Coaster) unless `first_order=true` and `member=false`.

**Guardrails:**
- Do not assume dependencies between attributes (e.g., courier ≠ automatic cushioning).
- Verify explicit conditions before adding e, f, or y.
- Prioritize birthday card (c) when `birthday=true`, overriding other potential conflicts.