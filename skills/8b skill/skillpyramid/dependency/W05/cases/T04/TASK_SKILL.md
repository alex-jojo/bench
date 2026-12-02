# Produce Shaped Joint Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:shape_joint` directly when the starting stock includes the necessary prerequisites and no prior processing has been performed.

## Possible Strategies
1. **Direct Shaping**: If `output:activate_joint` is available in starting_stock, directly execute `shape_joint` to produce the target output. 
2. **Activation First**: If `output:activate_joint` is not available, first run `activate_joint` to generate it, then proceed with `shape_joint`.

## Retrieved Lessons
- **dependency-w05-r04**: Direct shaping of activated joint is valid if `output:activate_joint` is pre-available. 
- **dependency-w05-r03**: Direct activation for target output is optimal when no dependencies exist. 
- **sequential-processing-for-product-delivery**: Submission workflow via `finish_work_order` requires all intermediate outputs to be completed.

## Execution Checklist
1. **Check Prerequisites**: Confirm `output:activate_joint` is available in starting_stock. If not, execute `activate_joint` first.  
2. **Execute shape_joint**: Run the joint-shaping station to produce `output:shape_joint`.  
3. **Verify Output**: Use `inspect` to confirm `output:shape_joint` is available.  
4. **Submit Work Order**: Use `finish_work_order` to submit the completed task.  

## Cautions
- **Missing Prerequisites**: If `output:activate_joint` is absent, omitting activation will fail `shape_joint`.  
- **Resource Limits**: Ensure sufficient work units (minimum 24) and calls (minimum 32) for sequential steps.  
- **No Redundant Steps**: Avoid reusing completed operations (e.g., re-running `shape_joint` after success).  

Current observations and environment feedback always override this skill.