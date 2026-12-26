---
name: dependency-w01-r01
description: |
  Provisional Skill: Direct Treatment for Treated Core Output (delegates to shared direct-tool-execution)
---

### Provisional Skill: Direct Treatment for Treated Core Output

**Observed Rule**:  
When the target is to produce `output:treat_core` and no prior processing exists (as indicated by empty `starting_stock`), applying the `treat_core` tool directly achieves the required output in one step. Inspection confirms availability, and submission via `finish_work_order` completes the task.

**Applicability**:  
This applies to work orders where the target is `output:treat_core` and no intermediate steps (e.g., `form_core`, `assemble_unit`) are required by the acceptance rules. The trajectory shows that `treat_core` can be executed without prerequisites in this specific case.

**Unresolved Cases**:  
- **Untested Possibility**: If `treat_core` required a prerequisite (e.g., `form_core` as input), this trajectory would not confirm its validity.  
- **Evidence-Ruled-Out Possibility**: The need for calibration (`calibrate_bench`) or joint operations (`shape_joint`, `activate_joint`) is excluded here, as they were not required for success in this instance.  

**Note**: A single example does not confirm universality. Alternative workflows (e.g., involving `form_core` → `treat_core`) remain plausible in other contexts.

# Direct Treatment for Treated Core Output

## Purpose
Delegate direct tool execution for producing `output:treat_core` when no prerequisites are required

## When to Use
When the target output is explicitly `output:treat_core` and no prior processing steps are required

## Inputs / Expected Context
- Empty starting_stock for `output:treat_core`
- No prior processing steps required
- Target output explicitly matches `output:treat_core`

## Workflow
[reuse skill: direct-tool-execution | when: target is output:treat_core with no prerequisites | provides: direct tool execution for core output]

## Verification
- Output is available in available_outputs after tool execution
- No missing_processing_prerequisite errors during execution

## Constraints / Guardrails
- Only applicable when `treat_core` requires no prerequisites
- Cannot be used if `form_core` or other intermediate steps are required
- Repeating the operation scrapps the workpiece

## Output
The specific output `output:treat_core` produced by the `treat_core` tool
