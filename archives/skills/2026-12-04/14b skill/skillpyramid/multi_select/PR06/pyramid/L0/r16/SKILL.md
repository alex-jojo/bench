---
name: multi-select-pr06-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R16):**

1. **Check C (Direct settlement documents):**  
   - **Applicable only when `settlement_channel` is `direct`.**  
   - In R16, `settlement_channel` is `platform`, so this check was **not required**.  
   - **Untested possibility:** Could apply if `settlement_channel` is `direct` and `settlement_region` is `domestic` (but this is speculative).  

2. **Check D (Platform payment authorization):**  
   - **Applicable when `settlement_channel` is `platform`.**  
   - In R16, this check was required and passed (`finding: consistent`).  
   - **Evidence:** `settlement_channel: platform` → triggers Check D.  

3. **Check F (Onsite staff credentials):**  
   - **Applicable when `onsite_service` is `true`.**  
   - In R16, `onsite_service: true` → Check F was required and passed.  
   - **Evidence:** `onsite_service: true` → triggers Check F.  

4. **Check E (Data processing terms):**  
   - **Not required when `data_access` is `none`.**  
   - In R16, `data_access: none` → Check E was **not inspected**.  
   - **Untested possibility:** May apply if `data_access` is `anonymous` or `personal` (requires further testing).  

5. **Check A (Entity identity) and B (Account ownership):**  
   - **Conditions unresolved.**  
   - In R16, both checks were required (`reward: 1`), but no attributes (e.g., `supplier_tier`, `data_access`) clearly explain this.  
   - **Alternative explanations:** Could depend on `supplier_tier: premium` or other unobserved attributes.  

---

**Procedure for Applying Rules:**  
- **Inspect checks based on attributes:**  
  - If `settlement_channel: platform` → inspect Check D.  
  - If `onsite_service: true` → inspect Check F.  
  - If `data_access: anonymous` or `personal` → inspect Check E.  
  - If `settlement_channel: direct` → inspect Check C.  
- **For unresolved checks (A, B):**  
  - Inspect them regardless of attributes (as in R16).  
- **Submit report:** Include all applicable checks with findings and evidence IDs. If any finding is defective, use `decision: request_changes`.  

**Caveats:**  
- Rules for A, B, and E are **provisional** and require further testing.  
- A single example (R16) cannot confirm universal rules (e.g., Check D may depend on other attributes).  
- Trajectory R16 confirms:  
  - `settlement_channel: platform` → Check D applies.  
  - `onsite_service: true` → Check F applies.  
  - `data_access: none` → Check E does **not** apply.  

**Final Note:** Always complete all applicable checks even if a defect is found (as in R16).
