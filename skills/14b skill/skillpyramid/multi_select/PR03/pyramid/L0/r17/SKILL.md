---
name: multi-select-pr03-r17
description: |
  Provisional Skill for Supplier Review
---

### Provisional Skill for Supplier Review

#### **Applicability Rules (Based on Public Attributes)**
1. **Check C (Direct settlement documents)**  
   - **Applies if**: `settlement_channel` is **direct**  
   - **Observation**: In trajectory **R17**, `settlement_channel` was **platform**, and this check was **not applicable** (reward 0). This aligns with the rule, as the check is irrelevant when the channel is not direct.

2. **Check D (Platform payment authorization)**  
   - **Applies if**: `settlement_channel` is **platform**  
   - **Observation**: In **R17**, `settlement_channel` was **platform**, and this check was **applicable** (reward 1). The finding was "consistent," confirming the rule.

3. **Check E (Data processing terms)**  
   - **Applies if**: `data_access` is **not none** (i.e., **anonymous** or **personal**)  
   - **Observation**: In **R17**, `data_access` was **none**, and this check was **not applicable** (reward 0). The absence of data access terms aligns with the rule.

4. **Check F (Onsite staff credentials)**  
   - **Applies if**: `onsite_service` is **true**  
   - **Observation**: In **R17**, `onsite_service` was **true**, and this check was **applicable** (reward 1). The finding was "consistent," confirming the rule.

5. **Check A (Entity identity)**  
   - **Unresolved**: No clear dependency on public attributes. In **R17**, this check was **applicable** (reward 1), but the condition (name match) is not tied to any public attribute. Further data is needed to determine if this is always required or depends on another factor.

6. **Check B (Account ownership)**  
   - **Unresolved**: No clear dependency on public attributes. In **R17**, this check was **applicable** (reward 1), but the condition (entity ID match) is not tied to any public attribute. Further data is needed to determine if this is always required or depends on another factor.

---

#### **Untested vs. Ruled-Out Possibilities**
- **Ruled Out**:  
  - **Check C** is irrelevant when `settlement_channel` is **platform** (trajectory **R17**, reward 0).  
  - **Check E** is irrelevant when `data_access` is **none** (trajectory **R17**, reward 0).  

- **Untested**:  
  - **Check A** and **Check B** have no clear public attribute dependencies. Their applicability cannot be generalized from this single example.  
  - **Check C** and **Check D** are mutually exclusive (based on `settlement_channel`), but this has not been tested in other scenarios.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on public attributes**:  
   - Use `settlement_channel` to determine **Check C** or **D**.  
   - Use `data_access` to determine **Check E**.  
   - Use `onsite_service` to determine **Check F**.  
2. **Handle unresolved checks (A and B)**:  
   - Perform inspections for **Check A** and **B** even if their conditions are unclear.  
   - Use the returned findings and evidence IDs in the report.  
3. **Submit report**:  
   - Include all applicable checks (based on observations).  
   - Use **approve** if all findings are "consistent"; otherwise, use **request_changes**.  

---

#### **Citations**
- **Check C/D**: Trajectory **R17**, steps 4 and 1 (rewards 0 and 1, respectively).  
- **Check E**: Trajectory **R17**, step 2 (reward 0).  
- **Check F**: Trajectory **R17**, step 6 (reward 1).  
- **Check A/B**: Trajectory **R17**, steps 3 and 5 (rewards 1).  

This skill avoids absolute claims (e.g., "always required") and preserves alternative explanations for unresolved checks.
