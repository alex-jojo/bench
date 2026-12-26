---
name: multi-select-pr09-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules
Based on trajectory **R07** (application `P1` with attributes: `settlement_region: overseas`, `settlement_channel: platform`, `data_access: none`, `onsite_service: true`, `supplier_tier: standard`):

1. **Check E (Data processing terms)**  
   - **Applicability**: **Inapplicable** when `data_access: none`.  
   - **Observation**: First inspection of E returned `reward: 0` (inapplicable) despite valid material (`terms_present` included all required fields). This suggests the check is **not required** if `data_access` is `"none"`.  

2. **Check F (Onsite staff credentials)**  
   - **Applicability**: **Required** when `onsite_service: true`.  
   - **Observation**: First inspection of F returned `reward: 1` (applicable). The `onsite_service: true` attribute directly triggers this check.  

3. **Check B (Account ownership)**  
   - **Applicability**: **Unresolved**.  
   - **Observation**: First inspection of B returned `reward: 1` (applicable), but no attributes directly link to this check. Further data is needed to determine dependencies (e.g., `data_access`, `supplier_tier`, or other attributes).  

---

#### Untested Possibilities vs. Ruled-Out Conditions
- **Ruled Out**:  
  - Check E is **not required** when `data_access: none` (trajectory R07).  
- **Untested**:  
  - Conditions for checks A, C, D, and unresolved aspects of B.  
  - Whether check B applies when `data_access: personal` or `supplier_tier: premium`.  

---

#### Procedure for Future Applications
1. **Inspect checks based on attributes**:  
   - **Always inspect F** if `onsite_service: true`.  
   - **Skip E** if `data_access: none`.  
   - **Inspect B** (and others) if attributes suggest relevance (e.g., account ownership verification).  

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` only if all applicable checks are `consistent`; otherwise, `request_changes`.  

---

#### Notes
- **Single-example limitations**: The above rules are provisional. For example, check B’s applicability may depend on unobserved attributes (e.g., `supplier_tier`).  
- **Trajectory R07** provides no data for checks A, C, or D. Their conditions remain unresolved.  

Cite: Trajectory R07 (steps 1–4), reward annotations, and material facts.
