---
name: multi-select-gb04-r16
description: |
  Gift Box Packing Rules for Profile-23 with Conditional Item Inclusion (reused core logic)
---

### Skill: Gift Box Packing Rules for Profile-23 with Conditional Item Inclusion (reused core logic)

#### Applicability Rules
[reuse skill: conditional-item-inclusion-based-on-attributes | when: order attributes are known | provides: core conditional item logic]

- **Item a (Tea):** Included via shared logic (member = true)  
- **Item b (Cookies):** Included via shared logic (first_order = true)  
- **Item d (Tasting sample):** Included via shared logic (first_order = true)  
- **Item c (Birthday card):** Subject to adjustment (excluded if gift_wrap = false)  
- **Items e, f, x, y:** Explicitly excluded (context-specific override)  

#### Packing & Sealing Procedure
1. **Invoke** `conditional-item-inclusion-based-on-attributes` to determine base items.  
2. **Adjust item c (Birthday card):** If `gift_wrap` is false, exclude it regardless of `birthday`.  
3. **Exclude items e, f, x, y:** Remove these items from the box even if conditions in shared logic suggest inclusion.  
4. **Pack items** based on the adjusted list.  
5. **Seal** the box only after confirming the box contains exactly the required items (no extras, no omissions).  

#### Unresolved Uncertainty
- **Item c (Birthday card):** The absence in R16 does not rule out a dependency on `birthday` alone. Further examples with `gift_wrap` false and `birthday` true are needed to confirm exclusion.  

#### Cited Evidence
- **Trajectory R16:** Steps 1–3 confirm inclusion of "a", "b", and "d" under `member`, `first_order`, and `first_order` conditions. The exclusion of "c" and other items supports the rules above.
