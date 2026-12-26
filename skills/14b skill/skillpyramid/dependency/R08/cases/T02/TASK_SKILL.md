# Dictionary Attachment Protocol  

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.  

## Purpose  
Data-preparation workflow to attach an account dictionary to a worksheet when the required deliverable is `dictionary_attached`.  

## Possible Strategies  
- Directly use `load_dictionary` to attach the dictionary, as this is the only tool that produces `dictionary_attached` (per dependency-r08-r04).  
- Confirm the base worksheet is present in `starting_stock` and that work units/calls are sufficient before execution.  

## Retrieved Lessons  
- **dependency-r08-r04**: `load_dictionary` is the sole mechanism to produce `dictionary_attached` and was sufficient for task completion in trajectory R04.  
- **data-preparation-workflow**: Requires validating the deliverable against `available_outputs` and ensuring prerequisites (like base worksheet) are met.  

## Execution Checklist  
1. **Verify base worksheet**: Confirm `base_worksheet` is in `starting_stock` (initial observation).  
2. **Check resources**: Ensure `work_units ≥ 1` and `remaining_calls ≥ 1` (inspect if needed).  
3. **Execute `load_dictionary`**: Attach the supplied account dictionary to the workbook.  
4. **Validate output**: Confirm `dictionary_attached` appears in `available_outputs` before publication.  

## Cautions  
- Ensure the environment actually supplies an account dictionary for `load_dictionary` to attach.  
- Avoid executing if `dictionary_attached` is already present (would void the candidate).  
- Publication must wait until `dictionary_attached` is explicitly in `available_outputs`.  

Current observations and environment feedback always override this skill.