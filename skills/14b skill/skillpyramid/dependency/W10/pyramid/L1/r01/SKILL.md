---
name: dependency-w10-r01
description: |
  Provisional Skill: Direct Core Treatment for Target Output with Prerequisite Delegation
---

### Provisional Skill: Direct Core Treatment for Target Output with Prerequisite Delegation

**Supported Rules**  
- The `treat_core` operation **suffices** to produce the required `output:treat_core` when no prior processing exists (as indicated by initial `available_outputs: []`).  
- Inspection confirms availability of `output:treat_core` after treatment, validating completion of the required process.  
- Submission via `finish_work_order` is valid once the target output is present.  

**Applicability**  
- This sequence applies when the work order **explicitly targets** `output:treat_core` and **no prerequisites** (e.g., `form_core`, `assemble_unit`) are mandated by the acceptance rules.  

**Unresolved Cases**  
- **Untested possibility**: Could prior steps like `form_core` or `calibrate_bench` be required in other configurations? (Not ruled out here, as this trajectory had no starting stock processing.)  
- **Ruled out**: No evidence supports needing intermediate steps (e.g., shaping or activating joints) for this specific target.  

**Observations**  
- Direct execution of `treat_core` → `inspect` → `finish_work_order` succeeded with 4 calls (vs. minimum 2).  
- No work-unit exhaustion or irreversible failure observed.  

**Preserved Alternatives**  
- Other trajectories might require dependencies (e.g., `form_core` → `treat_core`), but this case confirms standalone treatment is viable.

## Workflow
1. [reuse skill: core-formation-and-assembly-prerequisites | when: prerequisites required by downstream workflows | provides: foundational core and assembly outputs]  
2. Run `treat_core` tool to produce `output:treat_core`  
3. Run `inspect` to confirm availability of `output:treat_core`  
4. Submit via `finish_work_order` once target output is present  

## Verification
- Confirm `output:treat_core` is present in `available_outputs` after execution  
- Ensure no work-unit exhaustion or irreversible failures occurred during processing  
- Validate reuse reference only executes when prerequisites are explicitly required  

## Constraints / Guardrails
- This skill assumes no prerequisites are mandated by acceptance rules (per original applicability)  
- Reuse reference to `core-formation-and-assembly-prerequisites` is conditional and only active when prerequisites are required  
- Cannot be skipped or reordered within this atomic capability unless prerequisites are explicitly needed  

## Output
- `output:treat_core` (treated core)
