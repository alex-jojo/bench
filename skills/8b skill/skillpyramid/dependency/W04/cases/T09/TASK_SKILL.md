# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product through sequential core preparation, joint activation, assembly, calibration, tuning, packaging, and delivery within resource constraints.

## Possible Strategies
1. Execute core preparation (form_core → treat_core) using core-preparation-sequence
2. Activate and shape joints (activate_joint → shape_joint)
3. Assemble unit with shaped joint and core
4. Calibrate bench and tune unit for quality assurance
5. Package final product
6. Submit for delivery after verifying all outputs

## Retrieved Lessons
- **Core Preparation**: Must precede joint operations (dependency-w04-r10)
- **Joint Sequence**: Activation precedes shaping (dependency-w04-r04)
- **Delivery Requirements**: Requires package_unit before deliver (dependency-w04-r09)
- **Mandatory Steps**: Calibration (calibrate_bench) and tuning (tune_unit) are required (dependency-w04-r09)

## Execution Checklist
1. **Core Preparation**  
   - Execute `form_core` to produce `output:form_core`  
   - Execute `treat_core` to produce `output:treat_core`  
   - Verify via `inspect` that both outputs are available  

2. **Joint Activation**  
   - Execute `activate_joint` requiring `output:form_core`  
   - Verify `output:activate_joint` via `inspect`  

3. **Joint Shaping**  
   - Execute `shape_joint` requiring `output:activate_joint`  
   - Verify `output:shape_joint` via `inspect`  

4. **Unit Assembly**  
   - Execute `assemble_unit` requiring `output:form_core` and `output:shape_joint`  
   - Verify `output:assemble_unit` via `inspect`  

5. **Calibration**  
   - Execute `calibrate_bench` to produce `output:calibrate_bench`  
   - Verify via `inspect`  

6. **Tuning**  
   - Execute `tune_unit` requiring `output:assemble_unit` and `output:calibrate_bench`  
   - Verify `output:tune_unit` via `inspect`  

7. **Packaging**  
   - Execute `package_unit` requiring all prior outputs  
   - Verify `output:package_unit` via `inspect`  

8. **Delivery**  
   - Execute `deliver` only after confirming all outputs are available  
   - Verify via `inspect` that `output:delivered` is achieved  

## Cautions
- **Resource Limits**: 24 work units available - 6 steps consume 6 units (1 per step)  
- **Call Limits**: 32 remaining calls - 8 steps consume 8 calls  
- **Prerequisite Checks**: Missing any output (e.g., omitting package_unit) prevents delivery  
- **Sequential Dependency**: Cannot skip calibration/tuning steps  
- **Work Unit Management**: Monitor remaining units after each operation  
- **Submission**: Only use `deliver` when all required outputs are confirmed via `inspect`  

Current observations and environment feedback always override this skill.