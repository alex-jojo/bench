# Product Delivery with Pre-Prepared Core and Joint Outputs  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Product Assembly and Delivery when core, joint, and related outputs are partially pre-prepared  

## Possible Strategies  
1. Verify starting stock contains required base outputs (treated core, activated joint, formed core)  
2. Complete missing assembly steps (shape_joint, assemble_unit, package_unit) using available tools  
3. Confirm all required outputs are present through inspection  
4. Execute delivery using the specified submission tool  

## Retrieved Lessons  
- Core processing workflows from **dependency-w03-r18** show that treated/core/formed outputs often require sequential processing  
- Joint activation/shape dependencies from **dependency-w03-r04** indicate joint outputs may require additional processing  
- Assembly sequences from **dependency-w03-r09** suggest typical patterns of assemble → package → deliver  

## Execution Checklist  
1. [Inspect] Verify available_outputs includes `output:treat_core`, `output:form_core`, `output:activate_joint`  
2. [Shape Joint] If `output:shape_joint` is missing, run `shape_joint` to generate it (required for joint completeness)  
3. [Assemble] Run `assemble_unit` to produce `output:assemble_unit` (critical for product qualification)  
4. [Package] Run `package_unit` to generate `output:package_unit` (final assembly step)  
5. [Deliver] Use `deliver` tool when all required outputs are present  

## Cautions  
- Do not reprocess already-present outputs (risk scrapping workpiece)  
- Confirm work_units ≥ 3 before executing assembly steps (current work_units = 24)  
- Verify deliver tool is compatible with current output set (submission tool = `deliver`)  
- If inspection shows missing outputs, prioritize completing them before delivery  

Current observations and environment feedback always override this skill.