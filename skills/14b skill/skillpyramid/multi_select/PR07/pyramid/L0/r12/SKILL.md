---
name: multi-select-pr07-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Established Conditions from Observations (Trajectory R12):**

1. **Check C (Direct settlement documents)** applies when **settlement_channel is "direct"**.  
   - Observed in R12: `settlement_channel: "direct"` → Check C was required and passed with evidence `V1`.

2. **Check E (Data processing terms)** applies when **data_access is "personal"**.  
   - Observed in R12: `data_access: "personal"` → Check E was required and passed with evidence `V4`.

3. **Check F (Onsite staff credentials)** applies when **onsite_service is true**.  
   - Observed in R12: `onsite_service: true` → Check F was required and passed with evidence `V2`.

4. **Check B (Account ownership)** was required in R12, but its dependency is unresolved.  
   - `data_access: "personal"` and `supplier_tier: "premium"` were present, but no clear attribute link is evident from this single example.

5. **Check A (Entity identity)** was required in R12, but its dependency is unresolved.  
   - No attributes directly tied to its applicability (e.g., `supplier_name` or `credential_name` matching) are explicitly defined in the policy.

6. **Check D (Platform payment authorization)** was not required in R12.  
   - Since `settlement_channel: "direct"`, it is **not required** here. However, this does not rule out its applicability when `settlement_channel: "platform"` (untested in this case).

---

**Untested Possibilities vs. Ruled-Out Scenarios:**

- **Untested:**  
  - Whether Check D applies when `settlement_channel: "platform"`.  
  - Whether Check B or A applies under different combinations of attributes (e.g., `data_access: "anonymous"` or `onsite_service: false`).  
  - Whether Check E applies when `data_access: "none"` or `data_access: "anonymous"`.

- **Ruled Out (by Evidence):**  
  - Check D is **not required** when `settlement_channel: "direct"` (as in R12).  
  - Check C is **not required** when `settlement_channel: "platform"` (untested, but no evidence suggests otherwise).

---

**Procedure for Future Applications:**

1. **Inspect Checks Based on Attributes:**  
   - If `settlement_channel: "direct"` → Inspect **Check C**.  
   - If `data_access: "personal"` → Inspect **Check E**.  
   - If `onsite_service: true` → Inspect **Check F**.  
   - If `settlement_channel: "platform"` → Inspect **Check D** (currently untested).  

2. **Handle Ambiguities:**  
   - For **Check A** and **Check B**, inspect them if their attributes (e.g., `supplier_name`, `account_owner_entity_id`) are present, but note that their applicability rules remain unresolved.  

3. **Report Only Applicable Checks:**  
   - Include findings and evidence IDs from successful inspections.  
   - Use `approve` only if **all applicable checks** are consistent. Otherwise, use `request_changes`.

---

**Caveats:**  
- This skill is provisional and based on a single trajectory (R12).  
- A single example cannot establish universal rules (e.g., "always required" or "never required").  
- Unresolved dependencies (e.g., Check A, B) require further data to confirm.
