---
name: dependency-w01-r17
description: |
  Package Unit Requires Tune Unit
---

### Provisional Skill: **Package Unit Requires Tune Unit**

#### **Supported Rules**  
- **Dependency Rule**: The `package_unit` tool requires the `output:tune_unit` as a prerequisite.  
- **Applicability**: This rule applies to any task targeting `output:package_unit` where `output:tune_unit` is not already present in the starting stock or derived from prior steps.  
- **Unresolved Cases**: If `output:tune_unit` is absent and no tool produces it, the task cannot proceed without additional processing steps or inputs.  

#### **Observations**  
- The trajectory failed at step 5 when attempting `package_unit`, citing a **missing_processing_prerequisite**.  
- Prior steps completed `activate_joint`, `shape_joint`, `calibrate_bench`, and `assemble_unit`, but **`tune_unit` was never executed**.  
- The starting stock included `treat_core` and `form_core`, but **`tune_unit` was not part of the initial inputs or derived outputs**.  

#### **Distinguished Possibilities**  
- **Untested Possibility**: `package_unit` might require other outputs (e.g., `calibrate_bench` or `assemble_unit`).  
- **Evidence Rules Out**: The failure explicitly links the error to a missing prerequisite, and `tune_unit` is the only unexecuted tool in the sequence that could logically precede `package_unit` (based on tool dependencies and workflow logic).  

#### **Preserved Alternatives**  
- If `tune_unit` is not required, the failure might stem from an unobserved dependency (e.g., calibration or assembly steps).  
- The trajectory’s failure does not confirm or deny the necessity of `tune_unit` in all contexts, as this instance only tests one path.  

#### **Actionable Insight**  
To avoid failure, ensure `tune_unit` is executed before `package_unit` if `output:tune_unit` is a required input for the latter.

## Workflow
1. [reuse skill: direct-single-output-processing | when: tune_unit is required | provides: tune_unit]  
2. Execute the `package_unit` tool to produce its packaging-station output  
3. Inspect to confirm `output:package_unit` is available via `episode_completed_operations`  
4. Submit using `finish_work_order` to complete the task  

## Constraints / Guardrails  
- Only applicable when `output:tune_unit` is a required prerequisite for `package_unit`  
- Fails if `tune_unit` is not available through direct processing or prior steps  
- Does not handle sequential workflows requiring multiple prerequisites
