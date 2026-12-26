---
name: multi-select-pr03-r01
description: |
  Provisional Skill for Supplier Review Policy
---

### Provisional Skill for Supplier Review Policy

#### Applicability Rules Inferred
From the trajectory **R01** (steps 1–4), the following observations establish partial rules:

1. **Check D (Platform payment authorization)**  
   - **Applicable only when** `settlement_channel == "platform"`.  
   - In **R01**, `settlement_channel` was `"direct"`, and the first inspection of check D earned **reward 0**, indicating the check was **not required**. This aligns with the rule that the check applies **only when** the settlement channel is platform.

2. **Unresolved Conditions**  
   - **Checks A, B, C, E, F** lack sufficient evidence to define their applicability rules.  
   - For example, **check A (Entity identity)** was applied in **R01** (reward 1), but no attributes (e.g., `supplier_tier`, `data_access`) were explicitly tied to its requirement.  
   - **Check B (Account ownership)** was also applied in **R01** (reward 1), but no attribute dependency is evident from this single instance.

#### Untested vs. Ruled-Out Possibilities
- **Untested**:  
  - Whether checks A/B/C/E/F depend on attributes like `supplier_tier`, `data_access`, or `onsite_service`.  
  - Whether checks C, E, or F are required for applications with `onsite_service == true` or `data_access == "personal"`.  
- **Ruled Out**:  
  - Check D is **not required** when `settlement_channel == "direct"` (as in **R01**).  
  - A single example (e.g., **R01**) cannot confirm **always/never** rules for any check (per task instructions).

#### Procedure for Applying Rules
1. **Inspect check D** only if `settlement_channel == "platform"`.  
2. For other checks (A, B, C, E, F), **inspect all** (as their applicability conditions remain unresolved).  
3. Submit a report including **all applicable checks** (based on observed rewards and unresolved rules), their findings, and evidence IDs.  
4. Use `approve` only if **all applicable checks** have non-defective findings; otherwise, use `request_changes`.

#### Cited Evidence
- **Check D**: Trajectory **R01**, step 3 (reward 0 for `settlement_channel == "direct"`).  
- **Other checks**: No evidence links their applicability to specific attributes in **R01**.  

#### Notes
- This skill is provisional. Additional trajectories are needed to resolve dependencies for checks A, B, C, E, and F.  
- Avoid assuming always/never rules for unresolved checks.
