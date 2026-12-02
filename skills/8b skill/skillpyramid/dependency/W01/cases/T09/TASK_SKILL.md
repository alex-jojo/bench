# Product Fabrication and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver one qualified product by executing core formation, joint shaping, calibration, assembly, tuning, packaging, and final delivery in sequential order using direct single-output processing.

## Possible Strategies
1. Execute core formation (`form_core`) first to establish foundational output
2. Treat the formed core (`treat_core`) to prepare it for assembly
3. Calibrate the bench (`calibrate_bench`) to ensure precision
4. Shape and activate joints (`shape_joint`, `activate_joint`) for component readiness
5. Assemble the unit (`assemble_unit`) using prepared core and joints
6. Tune the assembled unit (`tune_unit`) for final adjustments
7. Package the tuned unit (`package_unit`) for delivery
8. Submit the completed product using `deliver` tool

## Retrieved Lessons
- **direct-single-output-processing**: Execute tools for single outputs without prerequisites
- **dependency-w01-r05**: Sequential processing with reuse of supplied outputs
- **dependency-w01-r16**: Tuning requires calibration prerequisite
- **dependency-w01-r07**: Assembly requires core and joint components

## Execution Checklist
1. **Form Core**  
   - Use `form_core` tool (costs 1 work unit)  
   - Verify `output:form_core` appears in `available_outputs` via `inspect`  

2. **Treat Core**  
   - Use `treat_core` tool (costs 1 work unit)  
   - Confirm `output:treat_core` via `inspect`  

3. **Calibrate Bench**  
   - Use `calibrate_bench` tool (no work unit cost)  
   - Validate `output:calibrate_bench` with `inspect`  

4. **Shape Joint**  
   - Use `shape_joint` tool (costs 1 work unit)  
   - Check `output:shape_joint` via `inspect`  

5. **Activate Joint**  
   - Use `activate_joint` tool (costs 1 work unit)  
   - Confirm `output:activate_joint` with `inspect`  

6. **Assemble Unit**  
   - Use `assemble_unit` tool (costs 1 work unit)  
   - Ensure core/joint outputs are available before execution  

7. **Tune Unit**  
   - Use `tune_unit` tool (costs 1 work unit)  
   - Requires `output:assemble_unit` from prior step  

8. **Package Unit**  
   - Use `package_unit` tool (costs 1 work unit)  
   - Final preparation before delivery  

9. **Deliver Product**  
   - Use `deliver` tool to submit completed product  
   - Confirm delivery success via `inspect`  

## Cautions
- **Resource Constraints**: 24 work units available - 7 steps require work units (total 7 units used)
- **Prerequisite Dependencies**: Strict order required (e.g., calibration before tuning)
- **Call Limit**: 32 remaining calls - 9 steps will use 9 calls
- **Failure Mode**: Repeating completed operations or missing prerequisites will scrap the workpiece
- **Order Sensitivity**: Assembly depends on core/joint outputs; reordering may fail

Current observations and environment feedback always override this skill.