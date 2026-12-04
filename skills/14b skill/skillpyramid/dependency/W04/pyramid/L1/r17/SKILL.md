---
name: dependency-w04-r17
description: |
  Provisional Skill: Packaging-Station Output Dependency with Core-Processing Reuse
---

### Provisional Skill: Packaging-Station Output Dependency

**Established Rules from Observations:**  
- To produce the **packaging-station output** (`output:package_unit`), the prerequisite **`assemble_unit`** must be completed. This was confirmed by the successful execution of `assemble_unit` (Step 4) before the failed `package_unit` attempt (Step 5).  
- The **`package_unit`** step failed due to a **missing processing prerequisite**, indicating that additional unmet requirements (e.g., `tune_unit`, `calibrate_bench`, or other unobserved dependencies) were necessary for acceptance.  

**Untested Possibilities vs. Ruled-Out Cases:**  
- **Ruled Out:** The failure of `package_unit` (Step 5) confirms that **`package_unit` cannot be executed without fulfilling its prerequisites**, even if `assemble_unit` is completed.  
- **Untested:** The specific missing prerequisite (e.g., `tune_unit`, `calibrate_bench`, or another unobserved input) remains unresolved. The evidence does not confirm whether these steps are required or if alternative paths (e.g., reusing `form_core`/`treat_core`) could suffice.  

**Preserved Alternative Explanations:**  
- The failure could stem from an untested dependency (e.g., `tune_unit` not being executed) or an unobserved rule requiring sequential calibration steps.  
- The acceptance rule for `package_unit` might involve **multiple prerequisites** not all explicitly inferred from the available outputs.  

**Actionable Insight:**  
Always verify that all prerequisites for `package_unit` (e.g., `tune_unit`, `calibrate_bench`, or other unobserved dependencies) are completed before attempting it, even if `assemble_unit` is present. This instance does not confirm an *always* or *never* rule but highlights a critical dependency that must be addressed.

## Inputs / Expected Context
- Starting stock with raw core material (no prior processing)
- No pre-existing `output:form_core` or `output:treat_core`
- `output:assemble_unit` must be completed

## Workflow
1. [reuse skill: core-processing | when: core processing required | provides: form_core and treat_core]
2. Execute `assemble_unit` to produce `output:assemble_unit`
3. Attempt `package_unit` to produce `output:package_unit`

## Verification
- Confirm `output:assemble_unit` is present in available_outputs
- Ensure `output:form_core` and `output:treat_core` are present from core-processing
- Ensure no repeated processing attempts (would scrap workpiece)
