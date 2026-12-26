---
name: multi-select-pr08-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Observed Conditions)
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is `"direct"`  
   - **Evidence**: In trajectory R03, `settlement_channel` was `"direct"`, and inspection of check C returned `reward=1` (applies).  
   - **Untested cases**: Whether check C applies when `settlement_channel` is `"platform"` (e.g., if the supplier uses a platform for payments).  

2. **Check A (Entity identity)**  
   - **Observed applicability**: Applied in R03 (reward=1), but no public attributes (e.g., `data_access`, `supplier_tier`) were explicitly tied to its requirement.  
   - **Unresolved**: No direct link to public attributes identified. Could be always required or dependent on unobserved conditions (e.g., presence of a credential).  

3. **Check B (Account ownership)**  
   - **Observed applicability**: Applied in R03 (reward=1), but no public attributes (e.g., `data_access`, `onsite_service`) were explicitly tied to its requirement.  
   - **Unresolved**: No direct link to public attributes identified. Could be always required or dependent on unobserved conditions (e.g., presence of an account owner).  

4. **Checks D, E, F**  
   - **Unobserved**: No inspections or rewards recorded in R03. Conditions for applicability remain unknown.  

---

#### Procedure for Applying Rules
1. **Inspect checks based on public attributes**:  
   - **Check C**: Always inspect if `settlement_channel` is `"direct"`.  
   - **Other checks**: No attribute-based rules observed; inspect if required by policy (e.g., always inspect A, B, or based on unobserved conditions).  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., check C in this case).  
   - If any applicable check has a `defective` finding, use `decision: request_changes`.  

---

#### Notes
- **Limitations**: Single example (R03) cannot confirm universal rules. For instance, check C’s rule (`settlement_channel: direct`) is provisional and requires validation across multiple applications.  
- **Preserve alternatives**: Check A and B may depend on unobserved attributes (e.g., `data_access` or `onsite_service`) or be always required. Further data is needed to resolve.  

**Cited Evidence**: Trajectory R03 (steps 1–3).
