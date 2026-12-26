---
name: dependency-w03-r12
description: |
  Provisional Skill: Activating the Joint Before Shaping using Direct Tool Execution
---

### Provisional Skill: Activating the Joint Before Shaping  
**Supported Rules**:  
- **Required Dependency**: `activate_joint` must be completed **before** `shape_joint` to produce the shaped joint output.  
- **Applicability**: This rule applies to work orders targeting `output:shape_joint` where the starting stock lacks pre-formed joints.  
- **Unresolved Cases**: The role of `calibrate_bench` or other tools (e.g., `form_core`) in shaping remains untested.  

**Observations**:  
- The trajectory failed at `shape_joint` due to a **missing prerequisite** (`activate_joint` not performed), confirming that `activate_joint` is necessary.  
- Earlier steps (e.g., `treat_core`, `calibrate_bench`, `form_core`) were completed but irrelevant to the failure.  
- The **evidence rules out** the possibility of producing `shape_joint` without `activate_joint`, but does not confirm if additional steps (e.g., `calibrate_bench`) are also required.  

**Alternative Explanations**:  
- `shape_joint` might require both `activate_joint` and `calibrate_bench` (or other tools), but this was not tested in the trajectory.  
- The failure could stem from unobserved resource constraints (e.g., work units) rather than missing dependencies.  

**Caveat**: A single failure does not establish an "always" rule. Further testing is needed to determine if `calibrate_bench` or other tools are also prerequisites.

## Workflow
1. [reuse skill: direct-tool-execution | when: activate_joint is needed | provides: activate_joint output]
2. Verify `output:activate_joint` is available via inspection.
3. Proceed to `shape_joint` only if `output:activate_joint` exists.

## Verification
Confirm the tool's output (`output:activate_joint`) is available in `available_outputs` before proceeding to `shape_joint`.

## Constraints / Guardrails
- Requires `output:activate_joint` to be completed before `shape_joint` can proceed.
- Does not enforce prerequisites for `calibrate_bench` or other tools, as their necessity remains untested.
- Assumes `direct-tool-execution` handles atomic tool execution without prerequisites.
