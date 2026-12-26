---
name: multi-select-pr02-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Observed Trajectory (R02)**
1. **Check A (Entity identity)**  
   - **Applicable**: Observed reward `1` in this episode.  
   - **Conditions**: No explicit public attribute dependency inferred from this single example. The check was applied, but the reward does not directly link to the public attributes (e.g., `settlement_region`, `settlement_channel`, etc.).  
   - **Unresolved**: Cannot confirm if this check is always required or conditional on specific attributes (e.g., `supplier_tier` or `data_access`).  

2. **Check B (Account ownership)**  
   - **Applicable**: Observed reward `1` in this episode.  
   - **Conditions**: No explicit public attribute dependency inferred. The check was applied, but the reward does not tie to the public attributes.  
   - **Unresolved**: Cannot confirm if this check is always required or conditional on attributes like `supplier_tier` or `settlement_channel`.  

3. **Check F (Onsite staff credentials)**  
   - **Inapplicable**: Observed reward `0` in this episode.  
   - **Conditions**: `onsite_service` is `false` in this application.  
   - **Hypothesis**: This check may apply **only when** `onsite_service` is `true`.  
   - **Untested**: No evidence confirms this rule definitively (requires testing applications with `onsite_service = true`).  

#### **Other Checks (C, D, E)**  
- **Unobserved**: Not inspected in this episode. No evidence to infer applicability.  
- **Hypothesis**: Their applicability may depend on attributes like `settlement_channel` (e.g., `direct` for C), `data_access` (e.g., `personal` for E), or `supplier_tier` (e.g., `premium` for D).  

#### **Procedure for Applying Rules**
1. **Inspect Check A and B** always, as they were applied in this episode (no evidence of inapplicability).  
2. **Inspect Check F** **only if** `onsite_service = true`.  
3. **For Checks C, D, E**:  
   - Use public attributes to infer potential dependencies (e.g., `settlement_channel = direct` for C, `data_access = personal` for E).  
   - If uncertain, inspect to avoid missing required checks.  

#### **Reporting**  
- Include findings from **all applicable checks** (A, B, and any others confirmed by inspection).  
- Use `approve` if all findings are consistent; `request_changes` if any defective findings are found.  

#### **Unresolved Cases**  
- **Check A/B**: No attribute dependency confirmed.  
- **Checks C/D/E**: No evidence to determine applicability rules.  
- **Check F**: Hypothesized rule (`onsite_service = true`) requires further testing.  

**Cite**: Trajectory R02, steps 1–3 (reward values and public attributes).
