---
name: multi-select-pr12-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R16)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied successfully with reward `1` when the applicant's name matched the credential name.  
   - **Condition**: No direct link to public attributes (name is not an attribute). Likely **always required**, but **unresolved** due to insufficient data.  
   - **Unresolved**: Need more examples to confirm if this check is always required or depends on attributes like `supplier_tier`.

2. **Check B (Account ownership)**  
   - **Observation**: Applied successfully with reward `1` when the applicant's entity ID matched the account owner's.  
   - **Condition**: Likely **always required**, but **unresolved**. No attributes directly correlate with this check.  
   - **Unresolved**: No evidence ties this check to any attribute (e.g., `supplier_tier` or `data_access`).

3. **Check F (Onsite staff credentials)**  
   - **Observation**: Inspected but received reward `0` (inapplicable) despite `onsite_service: true`.  
   - **Condition**: **Untested possibility** that this check is **not required** when `onsite_service: true`.  
   - **Evidence rules out**: Not required in this case, but **alternative explanation** could be that the material was defective (though finding was "consistent").  
   - **Unresolved**: Need more data to determine if `onsite_service` or other attributes (e.g., `data_access`) influence this check.

#### **Checks Not Observed in This Trajectory**
- **C (Direct settlement documents)**, **D (Platform payment authorization)**, **E (Data processing terms)**: No inspections recorded. **Unresolved** conditions; cannot infer applicability rules.

#### **Procedure for Future Applications**
1. **Always inspect checks A and B** (based on this trajectory’s success).  
2. **Inspect F only if** `onsite_service: true` (but note this may not be required, as seen in R16).  
3. **For C, D, E**: Inspect based on attributes (e.g., `settlement_region`, `settlement_channel`, `data_access`) if applicable, but **no rules are confirmed** yet.  
4. **Submit report** with findings from applicable checks and decision (`approve` if all findings are consistent; `request_changes` if any defective material is found).

#### **Caveats**
- **Single example limitations**: Cannot confirm always/never rules for A, B, or F.  
- **Material validity vs. applicability**: A defective material (e.g., mismatched names) may still earn a reward `1` if the check applies.  
- **Budget constraints**: Prioritize checks with confirmed applicability (A, B) to avoid exhausting the 12-call budget.  

#### **Trajectory Citations**
- **R16**: Steps 1–4 (checks A, B, F inspected; task success: true).  
- **Unresolved cases**: C, D, E, and attributes like `supplier_tier` for A/B.
