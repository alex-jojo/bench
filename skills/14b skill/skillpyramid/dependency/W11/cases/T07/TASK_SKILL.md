# Calibrated Fixture Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct-output-production for generating `output:calibrate_bench` when the starting stock contains `output:activate_joint` but the target output is not yet present.  

## Possible Strategies  
1. **Inspect** to confirm availability of `output:calibrate_bench` in starting_stock.  
2. If missing, execute `calibrate_bench` directly (no prerequisites required per dependency-w11-r06).  
3. Reinspect to validate output generation.  
4. Submit via `finish_work_order` once the target is achieved.  

## Retrieved Lessons  
- **dependency-w11-r06**: Confirms `calibrate_bench` is the sole producer of `output:calibrate_bench` and requires no other inputs beyond what’s in starting_stock.  
- **dependency-w11-r14**: Highlights the need to verify unobserved prerequisites (e.g., work_units ≥ 1) before executing `calibrate_bench`.  
- **dependency-w11-r20**: Emphasizes direct submission via `finish_work_order` when the target output is validated, avoiding redundant processing.  

## Execution Checklist  
1. **Inspect** to check `available_outputs` and confirm `output:calibrate_bench` is not present.  
2. **Verify work_units ≥ 1** (current resources: 24 work_units).  
3. Execute `calibrate_bench` to generate `output:calibrate_bench`.  
4. **Reinspect** to confirm `output:calibrate_bench` is now available.  
5. Use `finish_work_order` to submit the completed workpiece.  

## Cautions  
- Do not assume `calibrate_bench` requires unlisted prerequisites (e.g., `shape_joint`, `tune_unit`).  
- Avoid repeating `calibrate_bench` if the output is already present (risking workpiece scrapping).  
- If `inspect` reveals missing resources (e.g., work_units < 1), this skill cannot proceed and must be abandoned.  

Current observations and environment feedback always override this skill.