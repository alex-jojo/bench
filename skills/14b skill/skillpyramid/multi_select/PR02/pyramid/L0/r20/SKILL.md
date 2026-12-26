---
name: multi-select-pr02-r20
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Observed Applicability Rules**
From the trajectory **R20**, the following checks were applied and their conditions inferred:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Evidence**: In the example, `settlement_channel` was `"direct"`, and the check was applied (reward=1).  
   - **Ruled out**: Not required if `settlement_channel` is `"platform"` (reward=0 for Check D in the same case).

2. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In the example, `settlement_channel` was `"direct"`, and the check was inapplicable (reward=0).

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Evidence**: In the example, `data_access == "personal"`, and the check was applied (reward=1).

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Evidence**: In the example, `onsite_service == true`, and the check was applied (reward=1).

---

#### **Untested Possibilities**
- **Checks A (Entity identity) and B (Account ownership)**:  
  - **No attribute dependency identified** in the example. Their applicability is not tied to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
  - **Unresolved**: Whether these checks are always required or conditional on other factors (e.g., `supplier_tier == "premium"`). The example does not provide sufficient data to confirm or rule out attribute-based conditions.

---

#### **Key Constraints**
- **Single example limitation**: The trajectory only includes one application. This prevents confirming "always" or "never" rules for any check.  
- **Material validity vs. applicability**: A defective finding (e.g., Check F's `"onsite_qualification_invalid"`) does not negate the check's applicability (reward=1).  
- **No attribute overlap**: Checks A and B involve entity IDs and names, which are not among the five public attributes. Their applicability may be independent of the attributes or governed by unobserved rules.

---

#### **Procedure for Applying the Rules**
1. **For each check**, evaluate the public attributes of the current application.  
2. **Apply checks** based on the inferred rules:  
   - **C**: If `settlement_channel == "direct"`, inspect.  
   - **D**: If `settlement_channel == "platform"`, inspect.  
   - **E**: If `data_access` is `"anonymous"` or `"personal"`, inspect.  
   - **F**: If `onsite_service == true`, inspect.  
3. **For A and B**: Inspect unconditionally (based on the example), but note that this may require further validation.  
4. **Submit a report** with all applicable checks, their findings, and evidence IDs. Use `request_changes` if any finding is defective.  

---

#### **Unresolved Cases**
- **Checks A and B**: Need additional data to determine if they depend on attributes like `supplier_tier` or are always required.  
- **Interactions between attributes**: No evidence of combined conditions (e.g., `settlement_region` + `data_access`).  

This skill is derived from **trajectory R20**, where the checks were applied with the above conditions. Further observations are needed to refine rules for A and B.
