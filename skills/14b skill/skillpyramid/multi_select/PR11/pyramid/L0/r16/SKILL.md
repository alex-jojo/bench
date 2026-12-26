---
name: multi-select-pr11-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In this case, `data_access` was `"personal"`, and the check was marked applicable (`reward: 1`). The evidence confirmed all required terms were present.  
   - **Untested Possibility**: Could apply to other `data_access` tiers (e.g., `anonymous`) if the policy allows, but no evidence exists for this.  
   - **Ruled Out**: Not applicable when `data_access` is `"none"` (no evidence for this condition).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In this case, `onsite_service == false`, and the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply if `onsite_service == true`, but this remains untested.  
   - **Ruled Out**: Not applicable when `onsite_service == false` (confirmed by this trajectory).

3. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In this case, `settlement_channel == "direct"`, and the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply if `settlement_channel == "platform"` (no evidence for this condition).  
   - **Ruled Out**: Not applicable when `settlement_channel == "direct"` (confirmed by this trajectory).

4. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In this case, `settlement_channel == "direct"`, but the check was inapplicable (`reward: 0`).  
   - **Untested Possibility**: Could apply under other conditions (e.g., `settlement_region == "overseas"`), but no evidence exists.  
   - **Ruled Out**: Not applicable in this case, but this may not generalize without further testing.

5. **Check A (Entity identity)**  
   - **Observation**: `reward: 1` (applicable), but no direct attribute correlation was observed.  
   - **Untested Possibility**: Could depend on `supplier_tier == "premium"` (as in this case) or `data_access == "personal"` (also true here).  
   - **Ruled Out**: No conditions ruled out; insufficient data to determine dependency.

6. **Check B (Account ownership)**  
   - **Observation**: `reward: 1` (applicable), but no direct attribute correlation was observed.  
   - **Untested Possibility**: Could depend on `supplier_tier == "premium"` (as in this case) or `data_access == "personal"` (also true here).  
   - **Ruled Out**: No conditions ruled out; insufficient data to determine dependency.

---

#### **Procedure for Applying Rules**
1. **Identify Application Attributes**:  
   Use `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` to determine check applicability.

2. **Select Applicable Checks**:  
   - **Always required**: None (no rule confirmed).  
   - **Conditional**:  
     - Apply **Check E** if `data_access == "personal"`.  
     - Apply **Check F** if `onsite_service == true`.  
     - Apply **Check D** if `settlement_channel == "platform"`.  
     - Apply **Check C** if `settlement_channel == "direct"` (but note this may require further validation).  
     - **Check A** and **Check B** are untested; apply if no conflicting evidence exists.

3. **Submit Report**:  
   Include only checks marked applicable by the above rules. Use findings and evidence IDs from inspections. If any applicable check has a defective finding, submit `request_changes`; otherwise, submit `approve`.

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency confirmed; may require additional data.  
- **Check C**: Confirmed inapplicable in this case, but dependency unclear.  
- **Check D**: Confirmed inapplicable in this case, but dependency unclear.  

**Cite**: Trajectory R16, steps 1–6 (evidence IDs V1–V6).
