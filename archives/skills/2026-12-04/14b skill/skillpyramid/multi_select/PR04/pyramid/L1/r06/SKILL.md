---
name: multi-select-pr04-r06
description: |
  Provisional Skill for Supplier Application Review using shared applicability logic
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules Derived from Trajectory R06
1. **Check C (Direct settlement documents)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In R06, `settlement_channel == "direct"` and the check was **not** applicable (reward 0). This implies the check applies only when the channel is "platform".

2. **Check D (Platform payment authorization)**  
   - **Applicable when**: `settlement_channel == "platform"`  
   - **Evidence**: In R06, `settlement_channel == "direct"` and the check was **not** applicable (reward 0). This aligns with the check being required only for platform payments.

3. **Check E (Data processing terms)**  
   - **Applicable when**: `data_access != "none"` (i.e., "anonymous" or "personal")  
   - **Evidence**: In R06, `data_access == "none"` and the check was **not** applicable (reward 0). This suggests the check is required only when data access is non-nil.

4. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: In R06, `onsite_service == false` and the check was **not** applicable (reward 0). This indicates the check applies only when onsite service is required.

5. **Check A (Entity identity) and B (Account ownership)**  
   - **Unresolved**: No definitive pattern is evident from R06. Both checks were applicable (reward 1 for A, reward 1 for B) despite `data_access == "none"` and `onsite_service == false`. Further data is needed to determine their dependency on attributes.

---

#### Procedure for Applying Rules
1. **Determine applicable checks using shared logic**:
   [reuse skill: determine-check-applicability-based-on-attributes | when: evaluating check requirements | provides: list of applicable check IDs]

2. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all applicable checks are "consistent"; use `request_changes` if any finding is defective.  

---

#### Notes
- **Unresolved conditions**: Check A and B may depend on other attributes (e.g., `supplier_tier`), but this trajectory does not clarify their rules.  
- **Limitations**: This skill is provisional and derived from a single trajectory. Additional data is required to confirm or refine these rules.
