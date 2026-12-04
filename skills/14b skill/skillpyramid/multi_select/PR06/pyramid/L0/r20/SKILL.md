---
name: multi-select-pr06-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R20)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied in this case.  
   - **Possible Condition:** Always required, or tied to `supplier_name` being provided (which is always true).  
   - **Unresolved:** No clear attribute dependency. Requires further data to confirm.

2. **Check B (Account ownership):**  
   - **Observation:** Applied when `supplier_tier` was **premium**.  
   - **Possible Condition:** Required if `supplier_tier` is **premium**.  
   - **Unresolved:** No other examples to confirm this rule.

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied when `settlement_channel` was **direct**.  
   - **Established Rule:** Required if `settlement_channel` is **direct**.  
   - **Evidence:** Trajectory R20 (Step 3).

4. **Check D (Platform payment authorization):**  
   - **Unobserved:** Not inspected in this trajectory.  
   - **Unresolved:** No evidence to determine conditions.

5. **Check E (Data processing terms):**  
   - **Unobserved:** Not inspected in this trajectory.  
   - **Unresolved:** No evidence to determine conditions.

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Applied when `onsite_service` was **true**.  
   - **Established Rule:** Required if `onsite_service` is **true**.  
   - **Evidence:** Trajectory R20 (Step 1).

---

#### **Procedure for Applying Rules**

1. **Identify Attributes:**  
   Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application.

2. **Check Applicability:**  
   - **Check C:** If `settlement_channel` is **direct**, inspect.  
   - **Check F:** If `onsite_service` is **true**, inspect.  
   - **Check B:** If `supplier_tier` is **premium**, inspect.  
   - **Check A:** Always inspect (tentative; confirm with more data).  
   - **Check D/E:** No conditions identified; skip unless new evidence arises.

3. **Submit Report:**  
   Include findings for applicable checks. If any finding is **defective**, set `decision` to `request_changes`. Otherwise, `approve`.

---

#### **Unresolved Cases**

- **Check A:** No attribute dependency confirmed.  
- **Check B:** Only one example (supplier_tier: premium) observed.  
- **Check D/E:** No inspection data available.  

**Note:** This skill is provisional. Additional trajectories are required to confirm rules for Check A, B, D, and E.
