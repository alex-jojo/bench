# Product Assembly and Delivery Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-product-delivery: Complete all required processing steps to produce a qualified product and submit it for delivery acceptance.  

## Possible Strategies  
Follow a sequential processing chain from core formation through final delivery, reusing outputs where possible and adhering to resource constraints. Key lessons from retrieved skills include:  
- Core treatment (`treat_core`) and formation (`form_core`) must be completed before assembly.  
- Joint shaping (`shape_joint`) is a prerequisite for activation (`activate_joint`).  
- Delivery requires all intermediate outputs: `form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, and `package_unit`.  

## Retrieved Lessons  
- **sequential-product-assembly-delivery**: Confirms strict dependency ordering for core treatment, joint shaping, assembly, calibration, tuning, packaging, and delivery.  
- **dependency-w07-r08**: Highlights that delivery requires all outputs in the acceptance rule, with `package_unit` as the final prerequisite.  
- **dependency-w07-r01**: Demonstrates that core treatment alone can satisfy simpler targets but is insufficient for full product delivery.  

## Execution Checklist  
1. **Form and Treat Core**:  
   - Use `form_core` → `treat_core` (core formation and treatment).  
   - *Verify*: Confirm `output:form_core` and `output:treat_core` via `inspect`.  

2. **Shape and Activate Joints**:  
   - Use `shape_joint` → `activate_joint` (joint shaping and activation).  
   - *Verify*: Confirm `output:shape_joint` and `output:activate_joint` via `inspect`.  

3. **Assemble Functional Unit**:  
   - Use `assemble_unit` (requires completed core and shaped joints).  
   - *Verify*: Confirm `output:assemble_unit` via `inspect`.  

4. **Calibrate and Tune**:  
   - Use `calibrate_bench` (fixture calibration).  
   - Use `tune_unit` (requires assembled unit).  
   - *Verify*: Confirm `output:calibrate_bench` and `output:tune_unit` via `inspect`.  

5. **Package Final Product**:  
   - Use `package_unit` (requires tuned unit and calibrated fixture).  
   - *Verify*: Confirm `output:package_unit` via `inspect`.  

6. **Deliver Product**:  
   - Use `deliver` (requires all prior outputs: `form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`).  

## Cautions  
- **Strict Dependency Ordering**: Repeating a completed operation (e.g., re-running `form_core`) or skipping prerequisites (e.g., skipping `shape_joint` before `activate_joint`) permanently scraps the workpiece.  
- **Resource Constraints**: Monitor work units (initial: 24) and remaining calls (32) to avoid exhausting resources before completing delivery.  
- **Output Verification**: Use `inspect` after each step to confirm outputs are available before proceeding. Delivery must only be attempted when all required outputs are present.  

Current observations and environment feedback always override this skill.