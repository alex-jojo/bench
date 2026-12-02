---
name: dependency-w08-r14
description: |
  Provisional Skill: Joint Shaping as a Prerequisite for Assembly with Core Treatment
---

### Provisional Skill: Joint Shaping as a Prerequisite for Assembly with Core Treatment

#### **Supported Rules**  
1. **Shape Joint Before Assembling**:  
   The `assemble_unit` tool requires the `shaped_joint` output as a prerequisite. This is inferred from the failure of step 4, where `assemble_unit` was attempted without first producing `shaped_joint`. The `shape_joint` tool must be executed to generate this required input.  

2. **Form Core and Treat Core Are Independent**:  
   The `form_core` step (step 2) was successfully executed and did not interfere with the failure of `assemble_unit`. This suggests that `form_core` is not a direct prerequisite for `assemble_unit`, but the absence of `shaped_joint` was the critical missing input.  

3. **Starting Stock Provides Activated Joint and Treated Core**:  
   The initial `starting_stock` included `output:activate_joint` and `output:treat_core`, which are not prerequisites for `assemble_unit` in this case. This rules out the need to re-produce these outputs.  

#### **Unresolved Cases**  
- **Untested Possibility**:  
  The role of `calibrate_bench` or `tune_unit` in this workflow remains unexplored. While these tools are available, their necessity for the `assemble_unit` task is not established by the evidence.  

- **Alternative Explanations**:  
  The failure of `assemble_unit` could theoretically stem from other missing prerequisites (e.g., `calibrate_bench` output), but the observed error explicitly ties the failure to a missing prerequisite, which aligns with the absence of `shaped_joint`.  

#### **Observations**  
- **Confirmed**:  
  The `assemble_unit` tool failed due to a missing prerequisite (`shaped_joint`), not due to insufficient `treat_core` or `activate_joint`.  
- **Rules Out**:  
  The possibility that `assemble_unit` could be executed without `shaped_joint` is invalid in this context.  

#### **Applicability**  
This skill applies to work orders requiring `assemble_unit` output, where `shaped_joint` must be explicitly generated via `shape_joint` prior to assembly. Independent steps like `form_core` or `tune_unit` may still be required depending on the target deliverable.

## Workflow
1. [reuse skill: treat-core-production | when: treat_core required | provides: treat_core]  
2. [reuse skill: dependency-w08-r04 | when: shape_joint required | provides: shape_joint]  
3. [reuse skill: dependency-w08-r05 | when: assemble_unit required | provides: assemble_unit]  
4. Inspect available_outputs to confirm `output:assemble_unit` is present.  
5. Submit via `finish_work_order` to complete the work order.
