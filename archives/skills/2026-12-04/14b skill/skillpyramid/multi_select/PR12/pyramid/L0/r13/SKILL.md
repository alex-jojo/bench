---
name: multi-select-pr12-r13
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Based on Observed Trajectory R13**
**Application Attributes:**
- `settlement_region`: domestic  
- `settlement_channel`: direct  
- `data_access`: anonymous  
- `onsite_service`: true  
- `supplier_tier`: standard  

---

#### **Check A: Entity identity**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: Applicant name matched credential name.  
- **Rule**: **Always required** (no attributes tested; no evidence of conditional applicability).  
- **Unresolved**: No data links this check to any attributes. May be universally required.  

---

#### **Check B: Account ownership**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: Applicant and account owner entity IDs matched.  
- **Rule**: **Always required** (no attributes tested; no evidence of conditional applicability).  
- **Unresolved**: No data links this check to any attributes. May be universally required.  

---

#### **Check C: Direct settlement documents**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: `settlement_channel` was `direct`.  
- **Rule**: **Applies only when `settlement_channel` is `direct`.**  
- **Confirmed**: This trajectory satisfies the condition.  
- **Untested**: Whether it applies to `platform` channels.  

---

#### **Check D: Platform payment authorization**  
- **Observation**: **Not inspected** in this trajectory.  
- **Rule**: **Unresolved**. No evidence of applicability or conditions.  
- **Possibility**: May apply when `settlement_channel` is `platform` (opposite of Check C).  

---

#### **Check E: Data processing terms**  
- **Observation**: Applied and passed (`reward=1`).  
- **Evidence**: `data_access` was `anonymous`.  
- **Rule**: **Applies when `data_access` is `anonymous` or `personal`** (not `none`).  
- **Confirmed**: This trajectory satisfies the condition.  
- **Untested**: Whether it applies to `data_access: none`.  

---

#### **Check F: Onsite staff credentials**  
- **Observation**: **Not inspected** in this trajectory.  
- **Rule**: **Unresolved**. No evidence of applicability or conditions.  
- **Possibility**: May apply when `onsite_service` is `true` (as in this application).  

---

### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use **Check C** if `settlement_channel` is `direct`.  
   - Use **Check E** if `data_access` is `anonymous` or `personal`.  
   - Use **Check A** and **Check B** unconditionally (based on this trajectory).  
2. **Ignore untested checks** (D, F) unless attributes suggest applicability.  
3. **Submit report** with findings for applicable checks. If any finding is defective, use `request_changes`; otherwise, `approve`.  

---

### **Unresolved Cases**
- **Check D**: No data to confirm applicability.  
- **Check F**: No data to confirm applicability.  
- **Check A/B**: No attributes tested; may be universally required.  

**Cite**: Trajectory R13 (steps 1–5).
