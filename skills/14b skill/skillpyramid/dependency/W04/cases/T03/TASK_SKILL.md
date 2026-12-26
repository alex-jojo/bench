# Form Core Output Direct  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct core formation for a work order targeting `output:form_core` when the starting stock is unprocessed.  

## Possible Strategies  
Execute the `form_core` tool directly to generate the required output, as no prior processing steps are needed. Reuse the `finish_work_order` tool to submit the result.  

## Retrieved Lessons  
- **dependency-w04-r02 (Core Formation Dependency):** Confirms that `form_core` must be executed if the target output is not present in starting stock.  
- **dependency-w04-r11 (Form Core Prerequisites):** Indicates that `form_core` may require additional prerequisites (e.g., `output:calibrate_bench`), though this case assumes no prior processing.  
- **product-assembly-workflow:** Suggests `form_core` is a foundational step in assembly chains but does not require intermediate steps here.  

## Execution Checklist  
1. **Verify Starting Stock:** Confirm no prior processing has been performed (as indicated in `starting_stock`).  
2. **Check Resource Availability:** Ensure `work_units` ≥ 1 (current value: 24).  
3. **Execute `form_core`:** Run the core-forming station to generate `output:form_core`.  
4. **Inspect Output:** Use `inspect` to confirm `output:form_core` is in `available_outputs`.  
5. **Submit via `finish_work_order`:** Use the specified submission tool once the target output is confirmed.  

## Cautions  
- Do not assume prerequisites like `output:calibrate_bench` are unnecessary; verify via `inspect` if failures occur.  
- Repeating `form_core` after completion will scrap the workpiece.  
- Ensure `finish_work_order` is used as specified in the initial observation.  

Current observations and environment feedback always override this skill.