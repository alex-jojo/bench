---
name: multi-select-pr03-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R18)**

1. **Check A (Entity identity):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Always required, independent of attributes.  
   - **Unresolved:** No attribute correlation observed. Requires more data to confirm.

2. **Check B (Account ownership):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Always required, independent of attributes.  
   - **Unresolved:** No attribute correlation observed. Requires more data to confirm.

3. **Check C (Direct settlement documents):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Required when `settlement_channel == "direct"`.  
   - **Evidence:** Trajectory R18 used `settlement_channel: direct` and Check C was applicable.  
   - **Untested Possibility:** May also apply to other settlement channels (e.g., platform).  

4. **Check D (Platform payment authorization):**  
   - **Observation:** First inspection returned reward=0 (inapplicable).  
   - **Rule Hypothesis:** Required when `settlement_channel == "platform"`.  
   - **Evidence:** Trajectory R18 had `settlement_channel: direct`, so Check D was not required.  
   - **Untested Possibility:** Could apply to other settlement channels (e.g., direct).  

5. **Check E (Data processing terms):**  
   - **Observation:** Applied and found consistent (reward=1).  
   - **Rule Hypothesis:** Required when `data_access != "none"` (i.e., "anonymous" or "personal").  
   - **Evidence:** Trajectory R18 had `data_access: anonymous`, so Check E was applicable.  
   - **Untested Possibility:** May not apply if `data_access == "none"`.  

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Not inspected in this trajectory.  
   - **Rule Hypothesis:** Required when `onsite_service == true`.  
   - **Evidence:** Trajectory R18 had `onsite_service: false`, so Check F was not required.  
   - **Untested Possibility:** Could apply if `onsite_service == true`.  

---

#### **Procedure for Applying Rules**  
1. **Identify Public Attributes:**  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.  

2. **Apply Check Rules:**  
   - **Check C:** If `settlement_channel == "direct"`, inspect.  
   - **Check D:** If `settlement_channel == "platform"`, inspect.  
   - **Check E:** If `data_access != "none"`, inspect.  
   - **Check F:** If `onsite_service == true`, inspect.  
   - **Check A & B:** Always inspect (provisional).  

3. **Submit Report:**  
   Include findings and evidence IDs for all applicable checks. Use `approve` if all findings are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**  
- **Check A & B:** No attribute dependency confirmed; require additional data.  
- **Check C/D:** Hypothesized rules need validation across other `settlement_channel` values.  
- **Check E/F:** Hypothesized rules need validation for edge cases (e.g., `data_access == "none"`, `onsite_service == true`).  

**Cite:** Trajectory R18 (step rewards and inspection outcomes).
