---
name: multi-select-pr11-r08
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Based on Trajectory R08 (Application P1):**  
Observations establish the following applicability rules for checks A–F. Each rule is inferred from the first successful inspection and its reward (1 = applicable, 0 = inapplicable). Unresolved conditions are noted where evidence is insufficient.

---

#### **Check A: Entity identity**  
- **Applicability:** Always required.  
- **Evidence:** Reward = 1 (applies).  
- **Observation:** No attributes influence this check (e.g., `supplier_tier`, `data_access`).  
- **Unresolved:** No counterexamples in this trajectory.  

---

#### **Check B: Account ownership**  
- **Applicability:** Always required.  
- **Evidence:** Reward = 1 (applies).  
- **Observation:** No attributes (e.g., `settlement_region`, `onsite_service`) affect this check.  
- **Unresolved:** No counterexamples in this trajectory.  

---

#### **Check C: Direct settlement documents**  
- **Applicability:** Required only if `settlement_region = domestic` **and** `settlement_channel = direct`.  
- **Evidence:** Reward = 0 (inapplicable) in this case, where `settlement_region = overseas` and `settlement_channel = direct`.  
- **Unresolved:** No other examples to confirm if `settlement_region = domestic` triggers this check.  

---

#### **Check D: Platform payment authorization**  
- **Applicability:** Required only if `settlement_channel = platform`.  
- **Evidence:** Reward = 0 (inapplicable) in this case, where `settlement_channel = direct`.  
- **Unresolved:** No examples where `settlement_channel = platform` to confirm this rule.  

---

#### **Check E: Data processing terms**  
- **Applicability:** Required if `data_access = personal` **or** `data_access = anonymous`.  
- **Evidence:** Reward = 1 (applies) in this case (`data_access = personal`).  
- **Unresolved:** No examples where `data_access = none` to confirm inapplicability.  

---

#### **Check F: Onsite staff credentials**  
- **Applicability:** Required if `onsite_service = true`.  
- **Evidence:** Reward = 1 (applies) in this case (`onsite_service = true`).  
- **Unresolved:** No examples where `onsite_service = false` to confirm inapplicability.  

---

### **Procedure for Applying Rules**  
1. **Inspect checks** based on the inferred rules:  
   - Always inspect **A, B, E, F** (no attribute conditions).  
   - Inspect **C** only if `settlement_region = domestic` and `settlement_channel = direct`.  
   - Inspect **D** only if `settlement_channel = platform`.  

2. **Submit report** with findings for all applicable checks.  
   - If any check has a **defective finding** (e.g., inconsistent data), set `decision = request_changes`.  
   - Otherwise, set `decision = approve`.  

3. **Preserve alternative explanations** for unresolved conditions (e.g., `data_access = none`, `settlement_region = domestic` for Check C).  

---

### **Unresolved Cases**  
- **Check C:** No evidence confirms applicability when `settlement_region = domestic`.  
- **Check D:** No evidence confirms applicability when `settlement_channel = platform`.  
- **Check E/F:** No evidence confirms inapplicability when `data_access = none` or `onsite_service = false`.  

**Note:** These rules are provisional and must be validated with additional trajectories.
