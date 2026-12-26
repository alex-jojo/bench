---
name: multi-select-pr09-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R16**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and inspection returned reward **1**, confirming applicability.  
   - **Evidence**: `observation.facts` included valid certificate details (`valid_on_application_date: true`).  

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R16, `settlement_channel` was "direct", and inspection returned reward **0**, ruling out applicability.  

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Observation**: In R16, `data_access` was "none", and inspection returned reward **0**, ruling out applicability.  

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R16, `onsite_service` was `false`, and inspection returned reward **0**, ruling out applicability.  

---

#### **Unresolved Cases (Insufficient Evidence)**

- **Check A (Entity identity)**  
  - **Observation**: In R16, reward **1** indicated applicability, but no clear attribute combination (e.g., `data_access`, `supplier_tier`) explains this.  
  - **Possibility**: May depend on `data_access` (e.g., required when `data_access == "personal"`), but this is untested.  

- **Check B (Account ownership)**  
  - **Observation**: In R16, reward **1** indicated applicability, but no attributes (e.g., `supplier_tier`, `data_access`) clearly correlate.  
  - **Possibility**: May depend on `supplier_tier` (e.g., required for "standard" or "premium"), but this is untested.  

---

#### **Procedure for Future Applications**

1. **Inspect checks based on attributes**:  
   - Use **Check C** if `settlement_channel == "direct"`.  
   - Use **Check D** if `settlement_channel == "platform"`.  
   - Use **Check E** if `data_access` is "anonymous" or "personal".  
   - Use **Check F** if `onsite_service == true`.  

2. **Handle unresolved checks (A, B)**:  
   - **Check A**: Inspect if `data_access` is "personal" or "anonymous" (tentative).  
   - **Check B**: Inspect if `supplier_tier` is "standard" or "premium" (tentative).  

3. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C, D, E, F) and findings from inspections.  
   - Use `decision: "approve"` if all applicable checks are "consistent"; otherwise, `request_changes`.  

---

#### **Key Notes**  
- **Reward interpretation**: A reward of **1** confirms applicability for a check on its first valid inspection. A **0** may indicate inapplicability or defective material (e.g., Check E in R16).  
- **Unresolved checks**: A and B require further data to determine their conditions. Do not assume rules without explicit evidence.  
- **Trajectory reference**: R16 (steps 1–6) provides the basis for confirmed rules.  

This skill preserves alternative explanations for A and B and adheres to the policy of relying on at most two attributes per check.
