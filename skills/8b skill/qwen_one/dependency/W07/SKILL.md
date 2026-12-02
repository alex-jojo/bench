

### Reusable Skill: Sequential Processing with Prerequisite Checks

**Supported Rules:**  
1. **Prerequisite Dependency Rule**:  
   - **Applicability**: When a tool's input is not present in starting_stock or previously produced outputs.  
   - **Action**: Process prerequisite steps (e.g., `treat_core` before `form_core`, `activate_joint` before `shape_joint`) to ensure all inputs are available.  
   - **Example**: In `R02`, `form_core` was executed directly because `treat_core` was already in starting_stock.  

2. **Sequential Execution Rule**:  
   - **Applicability**: For multi-step outputs (e.g., `assemble_unit` requires `form_core`, `activate_joint`, `shape_joint`, and `treat_core`).  
   - **Action**: Execute tools in the order dictated by dependencies (e.g., `treat_core → form_core → activate_joint → shape_joint → assemble_unit`).  
   - **Example**: `R05` required 5 sequential steps to produce `assemble_unit`.  

3. **Inspection Verification Rule**:  
   - **Applicability**: After each tool execution, verify outputs via `inspect` to confirm availability.  
   - **Action**: Use `inspect` to check `available_outputs` and `episode_completed_operations` before proceeding.  
   - **Example**: `R01` used `inspect` after `treat_core` to confirm `output:treat_core` was produced.  

4. **Submission Rule**:  
   - **Applicability**: When the required output is achieved.  
   - **Action**: Use `finish_work_order` or `deliver` depending on the target (e.g., `finish_work_order` for local outputs, `deliver` for delivery orders).  
   - **Example**: `R01` submitted via `finish_work_order` after producing `output:treat_core`.  

**Unresolved Cases**:  
- **Ambiguity in Prerequisites**: Some tools (e.g., `calibrate_bench`) may require implicit dependencies not explicitly listed in starting_stock (e.g., `assemble_unit`).  
- **Parallel Paths**: Trajectories like `R07` and `R09` suggest optional steps (e.g., `tune_unit`, `package_unit`) may be added without affecting the core sequence, but their necessity depends on the target.  

**Key Observations**:  
- **Dependency Chains**: Outputs like `assemble_unit` depend on multiple intermediate steps (e.g., `form_core`, `activate_joint`).  
- **Error Handling**: Failed trajectories (e.g., `R11`, `R12`) highlight the need to check prerequisites before executing tools (e.g., `form_core` failed without `treat_core`).  
- **Efficiency**: Optimal paths minimize steps (e.g., `R01` required 2 steps for `treat_core`), while others (e.g., `R05`) require more due to missing starting_stock.  

**Skill Summary**:  
This skill ensures successful processing by systematically verifying prerequisites, executing tools in dependency order, and submitting the final output. It avoids errors by using `inspect` to confirm intermediate results and adapts to starting_stock availability. Unresolved cases (e.g., implicit dependencies) require further observation.