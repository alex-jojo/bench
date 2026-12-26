---
name: multi-select-pr05-r13
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules (from trajectory R13):
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: In R13, the application had `settlement_channel: platform`, and the first valid inspection of D returned a reward of `1` (indicating applicability). The check verified authorization entity and signature validity.

2. **Check B (Account ownership)**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence**: In R13, the check was performed and rewarded `1`, but no attributes (e.g., `supplier_tier`, `settlement_region`) were explicitly tied to its applicability. This may be a general requirement, but further data is needed to confirm.

3. **Check A (Entity identity)**  
   - **Applies unconditionally** (no attributes tested).  
   - **Evidence**: In R13, the check was performed and rewarded `1`, but no attributes influenced its applicability. The finding was a mismatch, but the check itself was required.

4. **Untested Checks (C, E, F)**  
   - **Check C (Direct settlement documents)**: Not inspected in R13.  
   - **Check E (Data processing terms)**: Not inspected in R13.  
   - **Check F (Onsite staff credentials)**: Not inspected in R13 (application had `onsite_service: false`, but this does not rule out the check's applicability; further data is needed).

---

#### Unresolved Cases:
- **Check B and A**: Their applicability may depend on attributes not observed in this example (e.g., `supplier_tier`, `data_access`). A single trajectory cannot confirm unconditional requirements.
- **Checks C, E, F**: No evidence exists to infer their conditions. They may depend on attributes like `data_access` (for E) or `onsite_service` (for F), but this remains unverified.

---

#### Procedure for New Applications:
1. **Inspect Check D** if `settlement_channel` is **platform**.  
2. **Inspect Check B and A** unconditionally (based on R13).  
3. **Inspect other checks** (C, E, F) only if additional attributes (e.g., `data_access`, `onsite_service`) suggest relevance.  
4. **Submit report** with findings, evidence IDs, and `request_changes` if any applicable check fails.

---

#### Notes:
- A single example cannot establish "always" or "never" rules.  
- Trajectory R13 confirms **Check D**'s dependency on `settlement_channel: platform`.  
- Alternative explanations for other checks remain unresolved.
