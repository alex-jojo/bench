# Product-Orion Assembly Workflow  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Manufacturing-assembly of a qualified product-orion by executing a validated sequence of core treatment, joint shaping, unit assembly, tuning, packaging, and submission.  

## Possible Strategies  
1. **Validate prerequisites** via inspection to confirm starting_stock contains no prior outputs.  
2. **Sequence processing steps** in dependency order: form_core → treat_core → shape_joint → activate_joint → assemble_unit → calibrate_bench → tune_unit → package_unit.  
3. **Reinspect** after each step to confirm outputs are generated and prerequisites are met.  
4. **Submit** via `finish_work_order` only when all required outputs are validated.  

## Retrieved Lessons  
- **workflow-composition-for-output-production**: Confirms the need for sequential processing with dependency checks and reinspection after each step.  
- **dependency-w11-r18**: Highlights that treated core is a prerequisite, and redundant steps like re-forming core are invalid.  
- **dependency-w11-r07**: Indicates that shape_joint, calibrate_bench, and tune_unit are critical for product-orion acceptance.  
- **dependency-w11-r20**: Emphasizes direct submission when all required outputs are present, avoiding redundant processing.  

## Execution Checklist  
1. **Inspect** to confirm starting_stock has no prior outputs (e.g., `output:treat_core` is absent).  
2. **Form core** via `form_core` (consumes 1 work unit).  
3. **Inspect** to confirm `output:form_core` is available.  
4. **Treat core** via `treat_core` (consumes 1 work unit).  
5. **Inspect** to confirm `output:treat_core` is available.  
6. **Shape joint** via `shape_joint` (consumes 1 work unit).  
7. **Inspect** to confirm `output:shape_joint` is available.  
8. **Activate joint** via `activate_joint` (consumes 1 work unit).  
9. **Inspect** to confirm `output:activate_joint` is available.  
10. **Assemble unit** via `assemble_unit` (consumes 1 work unit).  
11. **Inspect** to confirm `output:assemble_unit` is available.  
12. **Calibrate bench** via `calibrate_bench` (consumes 1 work unit).  
13. **Inspect** to confirm `output:calibrate_bench` is available.  
14. **Tune unit** via `tune_unit` (consumes 1 work unit).  
15. **Inspect** to confirm `output:tune_unit` is available.  
16. **Package unit** via `package_unit` (consumes 1 work unit).  
17. **Inspect** to confirm `output:package_unit` is available.  
18. **Submit** via `finish_work_order` when all required outputs (`form_core`, `treat_core`, `shape_joint`, `activate_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are validated.  

## Cautions  
- **Avoid repeating operations** after completion (e.g., re-running `form_core` after `treat_core` is present would scrap the workpiece).  
- **Verify output dependencies** before proceeding (e.g., `treat_core` must precede `assemble_unit`).  
- **Monitor work_units** to prevent exhaustion (24 units available; 8 steps in this workflow).  
- **Ensure all required outputs** are present before submission; partial completion may result in rejection.  

Current observations and environment feedback always override this skill.