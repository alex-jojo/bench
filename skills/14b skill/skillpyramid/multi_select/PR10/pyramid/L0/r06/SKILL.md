---
name: multi-select-pr10-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R06**
1. **Check C (Direct settlement documents)** applies when `settlement_channel` is **direct**.  
   - *Evidence*: In R06, `settlement_channel` was "direct," and the first inspection of Check C earned a reward of **1** (indicating applicability). The finding was "consistent" with valid documents.  
   - *Rule*: **Check C is required if `settlement_channel == "direct"`**.

2. **Check A (Entity identity)** applies regardless of attributes (tentative).  
   - *Evidence*: In R06, Check A was inspected and earned a reward of **1** (applicability). The finding was "subject_identity_mismatch," but this does not rule out the check's requirement.  
   - *Unresolved*: No attributes were explicitly tied to Check A’s applicability in this trajectory. Further data is needed to confirm if it is always required or depends on other attributes (e.g., `onsite_service` or `supplier_tier`).

3. **Check D (Platform payment authorization)** does **not** apply in this case.  
   - *Evidence*: In R06, Check D was inspected but earned a reward of **0** (inapplicability). The `settlement_channel` was "direct," and the check involves platform payments.  
   - *Rule*: **Check D is not required if `settlement_channel == "direct"`** (since platform payments are irrelevant here).  
   - *Untested Possibility*: Check D may apply if `settlement_channel == "platform"` (not observed in this trajectory).

#### **Other Checks (B, E, F)**
- **No evidence** was collected for Checks B, E, or F in this trajectory. Their applicability remains **unresolved**.  
- **Check B (Account ownership)** might depend on `supplier_tier` or `data_access`, but no data supports this.  
- **Check E (Data processing terms)** could relate to `data_access` (e.g., "personal" vs. "anonymous"), but this is speculative.  
- **Check F (Onsite staff credentials)** may depend on `onsite_service == true` (as in R06), but no inspection was performed here.

#### **Procedure for Future Applications**
1. **Inspect Check C** if `settlement_channel == "direct"`.  
2. **Inspect Check D** if `settlement_channel == "platform"` (not tested here).  
3. **Inspect Check A** unconditionally (tentative; requires confirmation).  
4. **For other checks (B, E, F)**, gather additional trajectories or apply default inspections if attributes suggest relevance (e.g., `onsite_service == true` for Check F).  

#### **Report Submission**
- Include findings from applicable checks (e.g., Check C and A in R06).  
- Use `request_changes` if any finding is defective (e.g., Check A’s "subject_identity_mismatch").  
- Avoid including untested checks (e.g., B, E, F) unless their conditions are met.  

#### **Limitations**
- This skill is **provisional** and based on a single trajectory (R06).  
- **No definitive rules** for Checks A, B, E, or F were established.  
- A single example cannot confirm "always" or "never" rules.  

*Cite: Trajectory R06, steps 1–4.*
