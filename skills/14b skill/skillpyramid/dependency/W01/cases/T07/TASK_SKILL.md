# Product Delivery Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product delivery using pre-processed core and joint components through assembly, tuning, packaging, and submission  

## Possible Strategies  
1. Confirm availability of pre-existing core and joint outputs via inspection  
2. Execute assembly, tuning, and packaging in sequence using available tools  
3. Submit via deliver when all required outputs are complete  

## Retrieved Lessons  
- **dependency-w01-r08** confirms that assembly (`assemble_unit`), tuning (`tune_unit`), packaging (`package_unit`), and delivery (`deliver`) form a valid sequence for product delivery when core/joint outputs are pre-present  
- **dependency-w01-r18** validates that core treatment and joint shaping outputs are sufficient prerequisites for later assembly steps  
- **dependency-w01-r09** establishes that sequential execution of assembly, tuning, and packaging is required for qualified product acceptance  

## Execution Checklist  
1. [Inspect](tools:inspect) to confirm availability of:  
   - `output:treated_core`  
   - `output:shaped_joint`  
   - `output:formed_core`  
   - `output:activated_joint`  
2. Execute [assemble_unit](tools:assemble_unit) to generate `output:assemble_unit`  
3. Execute [tune_unit](tools:tune_unit) to generate `output:tune_unit`  
4. Execute [package_unit](tools:package_unit) to generate `output:package_unit`  
5. [Deliver](tools:deliver) when all required outputs are available in `available_outputs`  

## Cautions  
- Do not reprocess already-present outputs (e.g., `treat_core`, `shape_joint`) to avoid scrapping the workpiece  
- Ensure `assemble_unit`, `tune_unit`, and `package_unit` are executed in sequence; reordering may invalidate acceptance rules  
- Monitor `work_units` (current: 24) and `remaining_calls` (current: 32) to avoid resource exhaustion  

Current observations and environment feedback always override this skill.