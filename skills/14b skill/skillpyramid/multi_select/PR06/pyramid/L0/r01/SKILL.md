---
name: multi-select-pr06-r01
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R01)**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: In R01, `settlement_channel` was "direct", and the check was applicable (reward 1).  
   - **Evidence**: `inspect(P1, C)` returned valid document facts (`valid_on_application_date: true`).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R01, `onsite_service` was true, and the check was applicable (reward 1).  
   - **Evidence**: `inspect(P1, F)` found an invalid onsite qualification (`qualification_valid: false`).

3. **Check A (Entity identity)**  
   - **Unresolved**: No clear attribute dependency.  
   - **Observation**: Check was applicable (reward 1) but no attributes (e.g., `supplier_tier`, `data_access`) directly linked to its requirement.  
   - **Note**: Requires further data to determine conditions (e.g., `supplier_tier == "premium"`?).

4. **Check B (Account ownership)**  
   - **Unresolved**: No clear attribute dependency.  
   - **Observation**: Check was applicable (reward 1), but no attributes (e.g., `settlement_region`) linked to its requirement.  
   - **Note**: May be universally required or tied to unobserved conditions.

5. **Check D (Platform payment authorization)**  
   - **Unresolved**: Not inspected in R01.  
   - **Observation**: No evidence to infer conditions (e.g., `settlement_channel == "platform"`?).

6. **Check E (Data processing terms)**  
   - **Unresolved**: Not inspected in R01.  
   - **Observation**: No evidence to infer conditions (e.g., `data_access == "personal"`?).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - If `settlement_channel == "direct"`, inspect **Check C**.  
   - If `onsite_service == true`, inspect **Check F**.  
   - Always inspect **Check A** and **Check B** (tentatively, pending further data).  

2. **Submit report**:  
   - Include findings for all applicable checks (e.g., `A`, `B`, `C`, `F` in R01).  
   - If any finding is defective (e.g., `F: onsite_qualification_invalid`), set decision to `request_changes`.  

3. **Handle unresolved checks**:  
   - Do not inspect **Check D** or **Check E** unless attributes like `settlement_channel == "platform"` or `data_access == "personal"` are present.  

---

#### **Key Notes**
- **Untested possibilities**:  
  - Check A/B may depend on `supplier_tier` or `data_access`.  
  - Check D/E may depend on `settlement_channel` or `data_access`.  
- **Evidence ruled out**:  
  - No attributes in R01 triggered Check D/E.  
- **Limitations**:  
  - Single example (R01) cannot confirm universal rules for A/B/D/E.  
  - Alternative explanations (e.g., Check A required for all applications) remain possible.  

**Cite**: Trajectory R01 (steps 1–5).
