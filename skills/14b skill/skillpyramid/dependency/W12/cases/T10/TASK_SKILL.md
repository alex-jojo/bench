# Product Delivery with Pre-Existing Treated Core  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Deliver a qualified product by completing required assembly, tuning, and packaging steps, leveraging the pre-existing `output:treat_core` in starting stock.  

## Possible Strategies  
1. Confirm `output:treat_core` is available via inspection.  
2. Execute missing processing steps in sequence: `shape_joint`, `calibrate_bench`, `tune_unit`, `assemble_unit`, `package_unit`.  
3. Verify all delivery requirements are met using `inspect`.  
4. Submit via `deliver` tool.  

## Retrieved Lessons  
- **dependency-w12-r10**: Reuse core treatment validation if needed, but avoid reprocessing `output:treat_core` (already present).  
- **dependency-w12-r07**: Ensure `calibrate_bench` and `tune_unit` precede `package_unit` to meet acceptance rules.  
- **dependency-w12-r05**: Validate `shape_joint` and `assemble_unit` are executed after core treatment is confirmed.  

## Execution Checklist  
1. **Confirm Starting Stock**:  
   - Use `inspect` to verify `output:treat_core` is available.  

2. **Execute Required Processing Steps**:  
   - Run `shape_joint` to produce `output:shape_joint` (joint shaping).  
   - Run `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration).  
   - Run `tune_unit` to produce `output:tune_unit` (unit tuning).  
   - Run `assemble_unit` to produce `output:assemble_unit` (unit assembly).  
   - Run `package_unit` to produce `output:package_unit` (unit packaging).  

3. **Verify Completion**:  
   - Use `inspect` to confirm all required outputs (`output:shape_joint`, `output:calibrate_bench`, `output:tune_unit`, `output:assemble_unit`, `output:package_unit`) are present.  

4. **Submit via Deliver**:  
   - Call `deliver` to finalize product delivery.  

## Cautions  
- **Avoid Redundancy**: Do not reprocess `output:treat_core` (already present in starting stock).  
- **Order Matters**: Ensure `calibrate_bench` and `tune_unit` are completed before `package_unit`.  
- **Resource Limits**: Monitor work unit consumption (24 available) to prevent failed operations.  
- **Single-Use Processing**: Repeating steps after completion scraps the workpiece.  

Current observations and environment feedback always override this skill.