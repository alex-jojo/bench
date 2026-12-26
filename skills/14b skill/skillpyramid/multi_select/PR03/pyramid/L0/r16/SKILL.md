---
name: multi-select-pr03-r16
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R16)**

1. **Check A (Entity identity)**  
   - **Observations**: Applied successfully (reward = 1).  
   - **Conditions**: No direct attribute link inferred from this single example. May depend on `supplier_name` and `credential_name` (not public attributes).  
   - **Unresolved**: Requires further data to determine if tied to any public attributes.

2. **Check B (Account ownership)**  
   - **Observations**: Applied successfully (reward = 1).  
   - **Conditions**: Likely tied to `settlement_channel = "platform"` (as in this case).  
   - **Unresolved**: No other examples to confirm this dependency.

3. **Check E (Data processing terms)**  
   - **Observations**: Applied successfully (reward = 1).  
   - **Conditions**: Likely required when `data_access ≠ "none"` (here, `data_access = "anonymous"`).  
   - **Evidence**: Terms were present in the application material.

4. **Checks C, D, F**  
   - **Status**: Untested in this trajectory.  
   - **Possibility**: May depend on other attributes (e.g., `settlement_region = "overseas"`, `onsite_service = true`, or `supplier_tier = "premium"`).  
   - **No evidence** to rule out or confirm applicability.

---

#### **Procedure for Applying Rules**

1. **Inspect checks A, B, E** if:  
   - `data_access ≠ "none"` (for E).  
   - `settlement_channel = "platform"` (for B).  
   - Always inspect A (tentatively, pending further data).

2. **Skip checks C, D, F** unless:  
   - `settlement_region = "overseas"` (for C).  
   - `onsite_service = true` (for F).  
   - `supplier_tier = "premium"` (for D or others).  

3. **Submit Report**:  
   - Include findings from applicable checks (A, B, E in this case).  
   - Use `decision = "approve"` if all findings are consistent.  

---

#### **Key Constraints**
- **Single example limitations**: Rules are provisional. For instance, Check B’s dependency on `settlement_channel` and Check E’s link to `data_access` require validation across multiple trajectories.  
- **No evidence** for checks C, D, F in this case; their applicability remains untested.  
- **Avoid assumptions**: Do not infer "always" or "never" rules from isolated observations.  

#### **Citations**
- Trajectory R16 (steps 1–4): Confirmed applicability of A, B, E.  
- No other trajectories provided for cross-verification.  

This skill balances observed patterns with the need for further validation.
