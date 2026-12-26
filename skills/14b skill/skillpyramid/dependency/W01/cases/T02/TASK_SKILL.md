# Product-Luma Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assembly of a qualified `product-luma` by executing core treatment, joint shaping, unit assembly, and packaging steps in sequence with output reuse.  

## Possible Strategies  
1. Execute core treatment (`treat_core`) and forming (`form_core`) to prepare core components.  
2. Shape (`shape_joint`) and activate (`activate_joint`) joints as preparatory steps.  
3. Assemble (`assemble_unit`) after validating core/joint prerequisites.  
4. Calibrate (`calibrate_bench`), tune (`tune_unit`), and package (`package_unit`) sequentially.  
5. Inspect to confirm all required outputs are available.  
6. Submit via `finish_work_order` when all acceptance rules are satisfied.  

## Retrieved Lessons  
- **dependency-w01-r18**: Core treatment (`treat_core`) and joint shaping (`shape_joint`) are foundational steps for product-luma, but incomplete without assembly and packaging.  
- **dependency-w01-r05**: Assembly requires `form_core` (dependent on `treat_core`) and sequential reuse of `shape_joint`/`activate_joint` outputs.  
- **modular-manufacturing-workflow**: Packaging (`package_unit`) and calibration (`calibrate_bench`) are required for final product acceptance.  

## Execution Checklist  
1. **Core Processing**:  
   - Execute `treat_core` (requires no prerequisites).  
   - Execute `form_core` (requires `treat_core` output).  

2. **Joint Preparation**:  
   - Execute `shape_joint` (requires no prerequisites).  
   - Execute `activate_joint` (requires `shape_joint` output).  

3. **Assembly Sequence**:  
   - Execute `assemble_unit` (requires `form_core` and `activate_joint` outputs).  

4. **Calibration and Tuning**:  
   - Execute `calibrate_bench` (requires no prerequisites).  
   - Execute `tune_unit` (requires `assemble_unit` output).  

5. **Packaging**:  
   - Execute `package_unit` (requires `tune_unit` output).  

6. **Verification**:  
   - Use `inspect` to confirm availability of:  
     - `output:treat_core`  
     - `output:form_core`  
     - `output:shape_joint`  
     - `output:activate_joint`  
     - `output:assemble_unit`  
     - `output:calibrate_bench`  
     - `output:tune_unit`  
     - `output:package_unit`  

7. **Submission**:  
   - Use `finish_work_order` when all required outputs are validated.  

## Cautions  
- Repeating completed operations (e.g., re-running `treat_core`) will scrap the workpiece.  
- Ensure prerequisite outputs (e.g., `treat_core` for `form_core`) are available before proceeding.  
- Monitor work units (24 available) to avoid exhausting resources during sequential processing.  
- Submission via `finish_work_order` must occur only when all product-luma acceptance outputs are confirmed.  

Current observations and environment feedback always override this skill.