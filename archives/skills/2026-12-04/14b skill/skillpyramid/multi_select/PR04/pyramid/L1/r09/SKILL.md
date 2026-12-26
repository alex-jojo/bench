---
name: multi-select-pr04-r09
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Applicability Determination**
[reuse skill: determine-check-applicability-based-on-attributes | when: determining check applicability based on attributes | provides: list of check IDs to inspect]

---

**Observed Applicability Rules (from R09, T15):**

1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - *Evidence*: In R09, `settlement_channel: direct` → Check C was inspected with reward **1** (applicable).  
   - *Unconfirmed*: No other examples yet to confirm this rule is universal.

2. **Check F (Onsite staff credentials)** does **not apply** when `onsite_service` is **false**.  
   - *Evidence*: In R09, `onsite_service: false` → Check F was inspected with reward **0** (inapplicable).  
   - *Unconfirmed*: No evidence yet for cases where `onsite_service: true`.

---

**Untested Possibilities (No evidence in R09):**

- **Check A (Entity identity)**: No rule inferred.  
  - *Unconfirmed*: No correlation between `supplier_name` or other attributes and Check A’s applicability.  
- **Check B (Account ownership)**: No rule inferred.  
  - *Unconfirmed*: No correlation between `settlement_region`, `supplier_tier`, or other attributes and Check B’s applicability.  
- **Check D (Platform payment authorization)**: Not inspected in R09.  
  - *Unconfirmed*: No data to determine conditions.  
- **Check E (Data processing terms)**: Not inspected in R09.  
  - *Unconfirmed*: No data to determine conditions.  

---

**Key Constraints:**

- A single example **cannot establish** an *always* or *never* rule.  
- **Check C** and **Check F** show tentative rules based on `settlement_channel` and `onsite_service`, but require more data to confirm.  
- **Alternative explanations** remain possible (e.g., Check F might apply under other conditions if `onsite_service: true` is not tested).  

**Next Steps for Validation:**  
Test Check F on applications with `onsite_service: true` to confirm its applicability. Test Check A/B/D/E with varied attributes to infer their rules. Validate the `determine-check-applicability-based-on-attributes` skill's logic against known examples.
