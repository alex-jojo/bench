# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially processing core components, assembling units, calibrating, tuning, packaging, and submitting for delivery.

## Possible Strategies
1. **Core Preparation**: Use pre-existing `output:form_core` and `output:treat_core` from starting stock.  
2. **Joint Processing**: Process `shape_joint` and `activate_joint` to fulfill assembly prerequisites.  
3. **Assembly**: Combine core and joint components into an intermediate unit.  
4. **Final Refinement**: Calibrate, tune, and package the unit for delivery.  
5. **Submission**: Validate all outputs before using the `deliver` tool.

## Retrieved Lessons
- **Core/ Joint Preparation** (dependency-w08-r18): `form_core` and `treat_core` are pre-satisfied, but `shape_joint` and `activate_joint` require processing.  
- **Assembly Sequence** (dependency-w08-r05): `assemble_unit` depends on `form_core`, `shape_joint`, and `activate_joint`.  
- **Delivery Workflow** (dependency-w08-r09): Final steps require `calibrate_bench`, `tune_unit`, `package_unit`, and `deliver` in sequence.  
- **Sequential Processing** (product-delivery-schema): All intermediate outputs must be validated before proceeding.

## Execution Checklist
1. **Confirm Starting Stock**:  
   - `output:treat_core` and `output:form_core` are already present.  
   - `shape_joint` and `activate_joint` are not present (require processing).  

2. **Process Joint Components**:  
   - `shape_joint` → produces `output:shape_joint` (1 work unit).  
   - `activate_joint` → produces `output:activate_joint` (1 work unit).  

3. **Assemble Unit**:  
   - `assemble_unit` requires `form_core`, `shape_joint`, and `activate_joint`.  
   - Execute `assemble_unit` → produces `output:assemble_unit` (1 work unit).  

4. **Calibrate Bench**:  
   - `calibrate_bench` → produces `output:calibrate_bench` (1 work unit).  

5. **Tune Unit**:  
   - `tune_unit` requires `calibrate_bench` → produces `output:tune_unit` (1 work unit).  

6. **Package Unit**:  
   - `package_unit` requires `assemble_unit` → produces `output:package_unit` (1 work unit).  

7. **Deliver Product**:  
   - Verify all outputs (`assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`, `form_core`, `treat_core`, `shape_joint`, `activate_joint`) are available.  
   - Use `deliver` to submit for delivery acceptance.  

## Cautions
- **Prerequisite Checks**: Skip steps if outputs are already present (e.g., `form_core`/`treat_core`).  
- **Work Unit Limits**: 24 work units are available; 7 steps consume 7 units, leaving 17 for contingencies.  
- **Submission Tool**: Use `deliver` only after all required outputs are confirmed.  
- **No Redundancy**: Repeating steps (e.g., `shape_joint`) scrapes the workpiece.  

Current observations and environment feedback always override this skill.