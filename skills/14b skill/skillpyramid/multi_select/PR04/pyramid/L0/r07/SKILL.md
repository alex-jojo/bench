---
name: multi-select-pr04-r07
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Established Applicability Rules**
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Evidence**: In trajectory **R07**, the check was applied and found consistent for an application with `settlement_channel: "platform"`. This aligns with the policy that checks depend on attributes, not IDs or material quality.  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Evidence**: In **R07**, `data_access: "anonymous"` triggered the check. While this does not confirm whether `data_access: "personal"` also requires the check (untested), the absence of `data_access: "none"` in this case supports the rule.  

---

#### **Unresolved Conditions**
- **Check A (Entity identity)**:  
  - **Observation**: Applied in **R07** but no attributes (e.g., `supplier_name`, `credential_name`) were explicitly tied to its applicability.  
  - **Possibility**: May always apply, but **cannot be confirmed** without testing applications where `supplier_name != credential_name`.  

- **Check B (Account ownership)**:  
  - **Observation**: Applied in **R07** with `supplier_tier: "premium"`.  
  - **Possibility**: May depend on `supplier_tier`, but **no evidence** rules out its use for `supplier_tier: "standard"`.  

- **Check C (Direct settlement documents)**:  
  - **Observation**: Not applied in **R07** (as `settlement_channel: "platform"`).  
  - **Possibility**: May apply when `settlement_channel: "direct"`, but **untested**.  

- **Check F (Onsite staff credentials)**:  
  - **Observation**: Not applied in **R07** (as `onsite_service: false`).  
  - **Possibility**: May apply when `onsite_service: true`, but **untested**.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Use **Check D** if `settlement_channel == "platform"`.  
   - Use **Check E** if `data_access != "none"`.  
   - For other checks (A, B, C, F), **inspect if unresolved conditions apply** (e.g., test `supplier_tier: "standard"` for Check B, `settlement_channel: "direct"` for Check C).  

2. **Submit report**:  
   - Include only checks with **confirmed applicability** (e.g., D and E in this case).  
   - Use findings and evidence IDs from inspections.  
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are found.  

---

#### **Notes**
- **Do not assume** checks are required based on names (e.g., "platform" in Check D does not imply it applies to all platform-related attributes).  
- **Preserve alternative explanations** for unresolved checks (e.g., Check A may always apply, but this cannot be confirmed without further data).  
- **Cite trajectory R07** as the sole evidence for Check D and E.  

This skill is provisional and requires additional data to confirm applicability for checks A, B, C, and F.
