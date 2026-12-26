

### Reusable Skill: Sequential Processing with Inspection and Submission

**Supported Rules:**
1. **Initial Inspection**: Begin by inspecting the starting stock to identify available outputs and prerequisites.  
   - *Applicability*: All work orders require this step to determine initial state and missing dependencies.  
   - *Example*: In R01, inspection confirmed the absence of `output:treat_core`, triggering direct processing.

2. **Dependency-Driven Processing**: Execute processing steps in the order dictated by dependencies.  
   - *Rule*: If a step's input is missing, prioritize producing it first.  
     - *Example*: In R05, `treat_core` was processed before `form_core` due to its dependency.  
     - *Counterexample*: R11 failed because `form_core` was attempted without `shape_joint`, violating dependency order.  
   - *Unresolved Cases*: Some steps (e.g., `assemble_unit`) may depend on multiple prerequisites (e.g., `form_core`, `shape_joint`), requiring explicit sequencing.

3. **Final Inspection and Submission**: After completing required outputs, inspect to confirm completion, then submit using the appropriate tool.  
   - *Rule*: Use `finish_work_order` for local/product targets; use `deliver` for delivery orders.  
     - *Example*: R01 used `finish_work_order` for `output:treat_core`, while R08 used `deliver` for product delivery.  
   - *Counterexample*: R18 failed due to premature submission without full processing (missing `tune_unit`).

**Key Observations:**
- **Prerequisite Checks**: All valid trajectories (e.g., R01–R10) followed dependency chains. Failed cases (e.g., R11–R20) failed due to missing prerequisites or reprocessing.  
- **Optimal Efficiency**: Successful workflows minimized calls by avoiding redundant steps (e.g., R05 completed all required outputs in 6 calls).  
- **Submission Tools**: The choice of submission tool depends on the target (e.g., `deliver` for delivery orders, `finish_work_order` for product acceptance).

**Unresolved Alternatives:**
- **Order of Non-Dependent Steps**: Some workflows (e.g., R07) included extra steps (e.g., `tune_unit`) not strictly required for the target. These may be optional but contribute to product quality.  
- **Parallel Processing**: While the instance enforces single-use processing, some trajectories (e.g., R05) suggest sequential dependency resolution as the standard approach.

**Skill Summary:**  
This skill ensures efficient task completion by inspecting the initial state, resolving dependencies in sequence, and submitting only after all required outputs are achieved. It avoids redundant or premature actions, adhering to observed success patterns.