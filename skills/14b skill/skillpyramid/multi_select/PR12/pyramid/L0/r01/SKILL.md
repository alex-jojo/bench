---
name: multi-select-pr12-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from R01, steps 1–3):
1. **Check D (Platform payment authorization)** applies **if** `settlement_channel == "platform"`.  
   - **Evidence**: In R01, `settlement_channel` was "platform", and inspection of D returned reward `1` (applicable).  
   - **Unresolved**: No evidence for when `settlement_channel == "direct"` (check C might be relevant here, but untested).

2. **Check E (Data processing terms)** applies **if** `data_access != "none"`.  
   - **Evidence**: In R01, `data_access == "anonymous"`, and inspection of E returned reward `1` (applicable).  
   - **Unresolved**: No evidence for `data_access == "personal"` (could also trigger E, but untested).

3. **Check B (Account ownership)** was applied (reward `1`), but **no attributes** directly link to its condition.  
   - **Unresolved**: No clear dependency on `supplier_tier`, `settlement_region`, or other attributes. May require further testing.

---

#### Untested Checks (No Observations in R01):
- **Check A (Entity identity)**: No inspection or reward data.  
- **Check C (Direct settlement documents)**: No inspection or reward data.  
- **Check F (Onsite staff credentials)**: `onsite_service == true` in R01, but no inspection. May be required for `onsite_service == true`, but untested.

---

#### Policy Constraints:
- Each check depends on **at most two attributes** (e.g., `settlement_channel` for D, `data_access` for E).  
- **No attribute** (e.g., `supplier_tier`) was confirmed to trigger any check in this episode.  
- **Material validity** (e.g., defective documents) does not override applicability rules (e.g., a defective check can still be applicable).

---

#### Procedure for Future Applications:
1. **Inspect D** if `settlement_channel == "platform"`.  
2. **Inspect E** if `data_access != "none"`.  
3. **Inspect B** (always or conditionally) if further data confirms its dependency (e.g., on `supplier_tier`).  
4. **Skip A, C, F** unless attributes like `onsite_service == true` or `settlement_channel == "direct"` are present.  
5. **Submit report** with findings for applicable checks. If any finding is **defective**, use `request_changes`; otherwise, `approve`.

---

#### Limitations:
- **Single-episode data** limits rule generalization (e.g., D and E may apply to other attribute combinations).  
- **No evidence** for checks A, C, F.  
- **No conflict** between observations and policy constraints (e.g., no check depends on more than two attributes).  

**Cite**: R01 (steps 1–3).
