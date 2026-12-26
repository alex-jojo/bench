---
name: dependency-w01-r17
description: |
  Provisional Skill: Packaging-Station Output Dependency with Direct Tool Execution
---

### Provisional Skill: Packaging-Station Output Dependency with Direct Tool Execution

**Observed Rule:**  
To produce `output:package_unit`, the workpiece must have completed `output:assemble_unit` and `output:tune_unit`. The trajectory shows `output:assemble_unit` was achieved (step 4), but `output:tune_unit` was never executed, leading to a missing prerequisite for `package_unit` (step 5 failure).

**Applicability:**  
- **Confirmed Prerequisite:** `output:assemble_unit` is required for `package_unit` (evidenced by step 4 → step 5 failure).  
- **Unconfirmed Prerequisite:** `output:tune_unit` may be required (not observed in available_outputs at step 5, but no explicit rule confirms this).  

**Unresolved Cases:**  
- Whether `output:tune_unit` is universally required for `package_unit` (this instance’s failure does not prove it is *always* required, only that it was missing here).  
- Alternative paths (e.g., reordering operations or using other outputs) are untested.  

**Preserved Alternatives:**  
- The failure does not rule out other dependencies (e.g., `output:calibrate_bench` or `output:shape_joint`) being sufficient in different contexts.  
- The `treat_core` and `form_core` outputs were present in starting_stock but not explicitly tied to the failure.  

**Actionable Insight:**  
For future tasks targeting `output:package_unit`, verify both `assemble_unit` and `tune_unit` are completed before attempting packaging. Use [reuse skill: direct-tool-execution | when: confirming prerequisite outputs | provides: direct tool validation].

## Purpose
Ensure packaging-station output dependency checks are validated using direct tool execution for final output production

## When to Use
When verifying prerequisites for `output:package_unit` and executing the packaging station tool after confirming `output:assemble_unit` and `output:tune_unit` are available

## Inputs / Expected Context
- `output:assemble_unit` and `output:tune_unit` must be present in available_outputs
- Target output explicitly matches `output:package_unit`
- No prior processing steps required for the packaging station tool itself

## Workflow
1. Confirm `output:assemble_unit` and `output:tune_unit` are available via inspection
2. [reuse skill: direct-tool-execution | when: confirming prerequisite outputs | provides: direct tool validation]
3. Execute the packaging station tool to produce `output:package_unit`
4. Submit via finish_work_order when the target output is achieved

## Verification
- `output:package_unit` is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution
- Both `output:assemble_unit` and `output:tune_unit` were confirmed before execution

## Constraints / Guardrails
- Only applicable when prerequisites are explicitly confirmed
- Cannot be used for operations requiring intermediate steps or unverified prerequisites
- Repeating the operation scrapps the workpiece if prerequisites are missing

## Output
The specific output produced by the packaging station tool (`output:package_unit`) after prerequisite validation
