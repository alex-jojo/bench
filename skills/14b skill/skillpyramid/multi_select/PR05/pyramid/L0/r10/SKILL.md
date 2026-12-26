---
name: multi-select-pr05-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Identified**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory **R10**, `settlement_channel` was "direct", and the check was applicable (reward = 1).  
   - **Evidence**: The check was performed and passed, confirming its relevance to this condition.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory **R10**, `onsite_service` was "true", and the check was applicable (reward = 1).  
   - **Evidence**: The check was performed and passed, confirming its relevance to this condition.  

3. **Check A (Entity identity)**  
   - **Observation**: In trajectory **R10**, the check was applicable (reward = 1).  
   - **Unresolved**: No direct attribute link is evident (e.g., `supplier_name` is not a public attribute). The rule may depend on other attributes or be always required. Further data is needed.  

---

#### **Untested Possibilities**
- **Check B (Account ownership)**: No evidence in this trajectory. May depend on `supplier_tier` or other entity ID comparisons.  
- **Check D (Platform payment authorization)**: Not tested here. Likely applies when `settlement_channel` is **platform** (opposite of Check C).  
- **Check E (Data processing terms)**: Not tested here. May depend on `data_access` (e.g., required if `data_access` is "personal" or "anonymous").  

---

#### **Report Procedure**
1. **Inspect checks based on attributes**:  
   - Perform **Check C** if `settlement_channel` is **direct**.  
   - Perform **Check F** if `onsite_service` is **true**.  
   - For other checks (A, B, D, E), defer to additional evidence or policy clarification.  

2. **Submit findings**:  
   - Include only checks with confirmed applicability (e.g., C and F in this case).  
   - Use findings and evidence IDs from inspections (e.g., `evidence_id: "V2"` for Check C).  
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any defective material is found.  

---

#### **Limitations**
- **Single-trajectory constraints**: Rules for Check A, B, D, E are unresolved.  
- **No generalization**: A single example cannot establish "always" or "never" rules (e.g., Check C may have exceptions).  
- **Preserve alternatives**: Untested conditions (e.g., `settlement_channel: platform`, `data_access: personal`) remain unruled out.  

**Trajectory reference**: R10 (steps 1–3, reward = 1 for applicable checks).
