# Shaped Joint Output Production  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Direct Output Production: Generate the required `output:shape_joint` by executing the joint-shaping station, ensuring no redundant operations and sufficient resources.  

## Possible Strategies  
1. **Direct Execution**: Since the target is `output:shape_joint` and no prior operations are listed in the starting stock, execute `shape_joint` directly.  
2. **Resource Validation**: Confirm at least 1 work unit remains before executing `shape_joint`.  
3. **Submission Protocol**: After successful execution, use `finish_work_order` to submit the workpiece.  

## Retrieved Lessons  
- **dependency-w08-r04**: Confirmed that `shape_joint` can be executed directly if the target is `output:shape_joint` and no prior operations are required.  
- **dependency-w08-r20**: Emphasizes verifying the starting stock to avoid reprocessing existing outputs (not applicable here, as no prior operations are listed).  
- **product-assembly-delivery-workflow**: Highlights the submission protocol via `finish_work_order` after all required outputs are available.  

## Execution Checklist  
1. **Verify Starting Stock**: Confirm no prior operations are listed (as per `starting_stock`).  
2. **Check Work Units**: Ensure at least 1 work unit remains (current: 24 units).  
3. **Execute `shape_joint`**: Run the joint-shaping station to produce `output:shape_joint`.  
4. **Inspect Output**: Confirm `output:shape_joint` is available in `available_outputs`.  
5. **Submit via `finish_work_order`**: Use the submission tool to finalize the work order.  

## Cautions  
- **No Redundant Operations**: Do not repeat `shape_joint` if `output:shape_joint` is already present (would scrap the workpiece).  
- **Resource Constraints**: Ensure at least 1 work unit remains post-execution (current: 24 units → 23 after `shape_joint`).  
- **Target Specificity**: Only use this skill if `output:shape_joint` is the sole required output in the acceptance rules.  

Current observations and environment feedback always override this skill.