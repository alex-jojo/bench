---
name: multi-select-gb03-r07
description: |
  Gift-Packing Skill for Profile-02 (Trajectory R07) with conditional item inclusion
---

# Gift-Packing Skill for Profile-02 (Trajectory R07)

## Purpose  
Pack required items for a specific customer profile while delegating conditional inclusion of `c` (Birthday card) and `e` (Decorative ribbon) to a shared logic component.

## When to Use  
Triggered by the observed profile: `member = true`, `first_order = false`, `birthday = false`.

## Inputs / Expected Context  
- Order attributes: `member`, `first_order`, `birthday`, `gift_wrap` (boolean values).  
- Shelf availability of items `a`, `b`, `d` (core items), with `c`/`e` handled via shared logic.  

## Workflow  
1. Pack **a (Tea)**, **b (Cookies)**, and **d (Tasting sample)** in any order.  
2. [reuse skill: conditional-inclusion-birthday-ribbon | when: `birthday` or `gift_wrap` is true | provides: conditional inclusion of `c` and `e`].  
3. Seal the box **only** when the box contains exactly one unit of **a**, **b**, and **d**, and any additional items included via the shared logic (e.g., `e` if `gift_wrap` is true).  

## Verification  
- Confirm **a**, **b**, and **d** are present.  
- Confirm **c** is **not** present (since `birthday = false` in this profile; handled by shared logic).  
- Confirm **e** is present **only if** `gift_wrap` is true (verified via shared logic).  
- Ensure no extraneous items are included.  

## Constraints / Guardrails  
- Only applies to this specific profile (`member = true`, `first_order = false`, `birthday = false`).  
- Relies on shared logic for `c` and `e` inclusion; assumes shelf availability of required items.  
- Does not handle other items or attributes (e.g., `courier`).  

## Output  
Exactly one unit of **a**, **b**, and **d**, with optional **e** if `gift_wrap` is true, and **no** **c** (since `birthday = false` in this profile).
