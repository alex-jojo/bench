# Product Delivery Assembly Sequence  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Assemble and deliver a product requiring sequential processing of pre-treated core components and activated joints, adhering to strict dependencies and resource constraints.  

## Possible Strategies  
1. Reuse pre-existing treated core, formed core, and activated joint outputs from starting_stock.  
2. Execute missing assembly steps in the sequence: shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit.  
3. Verify all required outputs are available via inspection before submission.  
4. Submit via deliver tool only after all acceptance rules are satisfied.  

## Retrieved Lessons  
- **product-assembly-delivery-workflow**: Confirms the sequential dependency chain for assembly (form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit).  
- **dependency-w08-r07**: Highlights that preprocessed outputs (treat_core, form_core, activate_joint) in starting_stock avoid redundant processing.  
- **dependency-w08-r03**: Emphasizes work unit constraints and the need to minimize calls by avoiding redundant inspections or reprocessing.  

## Execution Checklist  
1. **Inspect** to confirm starting_stock contains `output:treat_core`, `output:form_core`, and `output:activate_joint`.  
2. **Execute shape_joint** (requires `output:activate_joint` from starting_stock).  
3. **Execute assemble_unit** (requires `output:shape_joint` from previous step).  
4. **Execute calibrate_bench** (requires `output:assemble_unit` from previous step).  
5. **Execute tune_unit** (requires `output:calibrate_bench` from previous step).  
6. **Execute package_unit** (requires `output:tune_unit` from previous step).  
7. **Inspect** again to confirm all required outputs (`output:package_unit`, `output:form_core`, `output:treat_core`, `output:activate_joint`) are present.  
8. **Deliver** via the `deliver` tool only after all acceptance rules are satisfied.  

## Cautions  
- Avoid reprocessing completed steps (e.g., re-running `form_core` or `treat_core`) as this would scrap the workpiece.  
- Ensure sufficient work units remain (24 initially available, 6 consumed in this sequence).  
- Verify all prerequisites for each step (e.g., `assemble_unit` requires `shape_joint`) before execution.  
- Do not skip `package_unit` as it is a prerequisite for delivery acceptance.  

Current observations and environment feedback always override this skill.