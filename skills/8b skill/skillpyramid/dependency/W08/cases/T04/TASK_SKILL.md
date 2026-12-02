# Product Delivery Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Execute sequential processing of core treatment, joint shaping, assembly, calibration, tuning, and packaging to meet delivery requirements.  

## Possible Strategies  
1. Treat core to fulfill delivery prerequisites.  
2. Shape joint using preexisting activated joint.  
3. Form core as a foundational step.  
4. Assemble unit with formed core and shaped joint.  
5. Calibrate bench and tune unit for precision.  
6. Package unit to meet delivery acceptance rules.  
7. Submit via `deliver` tool once all outputs are confirmed.  

## Retrieved Lessons  
- **dependency-w08-r19**: Delivery requires `package_unit` and `treat_core` as foundational steps.  
- **dependency-w08-r04**: Shape joint directly using preexisting `activate_joint` after core treatment.  
- **dependency-w08-r09**: Sequential processing ensures all prerequisites are met before delivery.  

## Execution Checklist  
1. **Treat Core**:  
   - Run `treat_core` tool to produce `output:treat_core`.  
   - Verify `output:treat_core` is in `available_outputs` via `inspect`.  

2. **Shape Joint**:  
   - Run `shape_joint` tool to produce `output:shape_joint` (activated joint already present).  
   - Confirm `output:shape_joint` via `inspect`.  

3. **Form Core**:  
   - Run `form_core` tool to produce `output:form_core`.  
   - Validate `output:form_core` with `inspect`.  

4. **Assemble Unit**:  
   - Run `assemble_unit` tool with `output:form_core` and `output:shape_joint`.  
   - Ensure `output:assemble_unit` is confirmed via `inspect`.  

5. **Calibrate Bench**:  
   - Run `calibrate_bench` tool to produce `output:calibrate_bench`.  
   - Verify calibration output with `inspect`.  

6. **Tune Unit**:  
   - Run `tune_unit` tool to produce `output:tune_unit`.  
   - Confirm tuning output via `inspect`.  

7. **Package Unit**:  
   - Run `package_unit` tool to produce `output:package_unit`.  
   - Validate packaging output with `inspect`.  

8. **Deliver Product**:  
   - Submit via `deliver` tool once all outputs are confirmed.  

## Cautions  
- **Work Unit Limits**: Monitor remaining work units to avoid exhaustion.  
- **Single-Use Compliance**: Repeating any step after completion scraps the workpiece.  
- **Prerequisite Order**: Disrupting sequence (e.g., tuning before assembly) causes workflow failure.  
- **Inspection**: Always verify outputs via `inspect` before proceeding.  
- **Submission**: `deliver` requires `output:package_unit` and `treat_core` to succeed.  

Current observations and environment feedback always override this skill.