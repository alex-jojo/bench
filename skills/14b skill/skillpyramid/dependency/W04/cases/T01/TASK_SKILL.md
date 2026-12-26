# Product-Solis Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacture and deliver a qualified product-solis by sequentially processing core/joint components, assembling, tuning, packaging, and submitting via `finish_work_order`.  

## Possible Strategies  
Follow the observed sequence:  
1. Process core (form → treat) and joints (activate → shape).  
2. Assemble, tune, and package the unit.  
3. Submit via `finish_work_order` after verifying all required outputs.  

## Retrieved Lessons  
- **product-assembly-workflow**: Sequential processing of core/joint operations, assembly, tuning, packaging is critical.  
- **dependency-w04-r18**: Product-solis requires `assemble_unit` and `package_unit` in addition to core/joint outputs.  
- **dependency-w04-r06**: Direct execution of tools like `form_core` and `treat_core` is valid when starting from unprocessed stock.  

## Execution Checklist  
1. **Form Core**: Use `form_core` to generate `output:form_core` (consumes 1 work unit, 1 call).  
2. **Treat Core**: Use `treat_core` to generate `output:treat_core` (consumes 1 work unit, 1 call).  
3. **Activate Joint**: Use `activate_joint` to generate `output:activate_joint` (consumes 1 work unit, 1 call).  
4. **Shape Joint**: Use `shape_joint` to generate `output:shape_joint` (consumes 1 work unit, 1 call).  
5. **Assemble Unit**: Use `assemble_unit` to generate `output:assemble_unit` (consumes 1 work unit, 1 call).  
6. **Tune Unit**: Use `tune_unit` to generate `output:tune_unit` (consumes 1 work unit, 1 call).  
7. **Package Unit**: Use `package_unit` to generate `output:package_unit` (consumes 1 work unit, 1 call).  
8. **Verify Outputs**: Use `inspect` to confirm availability of all required outputs: `output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, `output:package_unit`.  
9. **Submit**: Use `finish_work_order` to submit the product-solis (no work unit cost, 1 call).  

## Cautions  
- Repeating any operation (e.g., re-running `form_core`) will scrap the workpiece.  
- Ensure all prerequisites (e.g., `output:form_core` for `treat_core`) are completed before proceeding.  
- Monitor work units (24 available) and remaining calls (32) to avoid exhausting resources mid-process.  
- If `finish_work_order` fails, verify all outputs are present and dependencies are met.  

Current observations and environment feedback always override this skill.