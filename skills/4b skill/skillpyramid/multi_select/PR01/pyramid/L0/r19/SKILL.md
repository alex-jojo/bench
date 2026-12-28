---
name: multi-select-pr01-r19
description: |
  Skill Output
---

### Skill Output

#### **Applicability Rules Inferred from Trajectory R19**
1. **Check B (Account ownership)**  
   - **Applicability**: Always required, regardless of public attributes.  
   - **Evidence**: The check was successfully inspected (reward=1) and found consistent in R19, even though the public attributes (settlement_region, settlement_channel, etc.) do not directly relate to account ownership.  
   - **Unresolved**: The policy allows checks to depend on attributes not explicitly listed, but this example suggests Check B is always required.  

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when **settlement_channel is "platform"**.  
   - **Evidence**: In R19, the application has `settlement_channel = "platform"`, and Check D was inspected (reward=1) and found consistent.  
   - **Unresolved**: No evidence for cases where `settlement_channel = "direct"`.  

3. **Check A (Entity identity)**  
   - **Applicability**: Not determined by public attributes.  
   - **Evidence**: Inspected (reward=1) and found a mismatch in R19, but the public attributes (e.g., `data_access = "anonymous"`, `supplier_tier = "standard"`) do not directly influence this check.  
   - **Unresolved**: The check may depend on material data (e.g., credential names) rather than public attributes.  

#### **Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**:  
  - **Check C (Direct settlement documents)**: Not inspected in R19. Its applicability depends on `settlement_channel` (e.g., "direct"), but no evidence is available.  
  - **Check E (Data processing terms)**: Not inspected. Its applicability may depend on `data_access` (e.g., "personal" vs. "anonymous"), but no evidence is available.  
  - **Check F (Onsite staff credentials)**: Not inspected. Its applicability may depend on `onsite_service = true`, but no evidence is available.  

- **Ruled-Out**:  
  - **Check C** is not required if `settlement_channel = "direct"`, but this is untested.  
  - **Check E** is not required if `data_access = "none"`, but this is untested.  

#### **Procedure for Applying Rules**  
1. **Check B**: Always inspect.  
2. **Check D**: Inspect if `settlement_channel = "platform"`.  
3. **Check A**: Inspect if the material data (e.g., credential names) indicates a mismatch.  
4. **Other checks (C, E, F)**: Inspect only if their dependencies (e.g., `settlement_channel`, `data_access`, `onsite_service`) are met, but no evidence is available for these cases.  

#### **Final Report Submission**  
For a new application:  
- **Inspect Check B** (always required).  
- **Inspect Check D** if `settlement_channel = "platform"`.  
- **Inspect Check A** if material data (e.g., credential names) indicates a mismatch.  
- **Submit a report** with findings from all applicable checks, using the `submit_report` tool. If any finding is defective (e.g., Check A mismatch), decide `request_changes`; otherwise, `approve`.  

#### **Citations**  
- **Trajectory R19, Step 1**: Check B applied and found consistent.  
- **Trajectory R19, Step 2**: Check D applied and found consistent (due to `settlement_channel = "platform"`).  
- **Trajectory R19, Step 3**: Check A applied and found a mismatch (material data, not public attributes).  

This skill preserves alternative explanations (e.g., Check A depends on material data) and distinguishes untested cases (e.g., Check C, E, F).
