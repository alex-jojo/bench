# Product Delivery Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Produce and deliver a qualified product by executing core formation, joint preparation, unit assembly, tuning, packaging, and final delivery in sequence, leveraging pre-existing treated core stock.  

## Possible Strategies  
1. **Direct Core Formation**: Use the pre-existing treated core to produce the formed core directly via `form_core` (no need to re-treat).  
2. **Sequential Processing**: Execute joint shaping and activation, unit assembly, tuning, and packaging in order to fulfill delivery acceptance rules.  
3. **Final Submission**: Confirm all required outputs are complete before using the `deliver` tool.  

## Retrieved Lessons  
- **dependency-w03-r02**: `form_core` can be applied directly to `treat_core` from starting stock.  
- **dependency-w03-r08**: Required outputs for delivery include `activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`, and `package_unit`.  
- **dependency-w03-r18**: Submission via `deliver` is invalid without all required outputs; use `inspect` to verify completeness.  

## Execution Checklist  
1. **Confirm Treated Core Availability**:  
   - Use `inspect` to verify `treat_core` is present in starting stock.  
2. **Form Core**:  
   - Execute `form_core` to produce `form_core` output.  
3. **Shape and Activate Joints**:  
   - Run `shape_joint` (requires `treat_core` as input).  
   - Run `activate_joint` (requires `shape_joint` output).  
4. **Assemble and Tune Unit**:  
   - Execute `assemble_unit` (requires `form_core` and `activate_joint` outputs).  
   - Run `tune_unit` (requires `assemble_unit` output).  
5. **Package Product**:  
   - Use `package_unit` (requires `tune_unit` output).  
6. **Final Delivery**:  
   - Call `deliver` only after confirming all outputs (`form_core`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`) are available via `inspect`.  

## Cautions  
- **Pre-existing Treated Core**: Avoid redundant `treat_core` processing.  
- **Resource Limits**: Optimize order to stay within 24 work units and 32 calls.  
- **Submission Validation**: Always use `inspect` before `deliver` to prevent rejection due to missing outputs.  
- **Prerequisite Dependencies**: Ensure each step’s inputs (e.g., `shape_joint` requires `treat_core`) are completed before proceeding.  

Current observations and environment feedback always override this skill.