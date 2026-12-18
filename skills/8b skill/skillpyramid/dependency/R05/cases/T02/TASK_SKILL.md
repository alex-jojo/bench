# Attach Dictionary and Publish Worksheet

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Attach the account dictionary to the worksheet and publish the deliverable once the `dictionary_attached` output is confirmed.

## Possible Strategies
1. Load the account dictionary using `load_dictionary` to produce `dictionary_attached`.
2. Verify `dictionary_attached` is in `available_outputs` via `inspect`.
3. Publish the worksheet using `publish` once the dictionary is attached.

## Retrieved Lessons
- **load-dictionary**: Attach the account dictionary as a prerequisite for downstream operations. This must be done before any steps requiring dictionary linkage.
- **dependency-r05-r01**: Ensure `dictionary_attached` is available before proceeding to publication. This avoids irreversible failures due to missing prerequisites.

## Execution Checklist
- **Call `load_dictionary`**: Attach the account dictionary to the workbook.  
- **Check `inspect`**: Confirm `dictionary_attached` appears in `available_outputs`.  
- **Call `publish`**: Submit the worksheet for delivery once the dictionary is attached.  

## Cautions
- **Work Unit Limit**: Only 2 work units are available. Ensure `load_dictionary` (1 work unit) is used efficiently.  
- **Single-Use Operations**: `load_dictionary` and `publish` cannot be reapplied once performed.  
- **Prerequisite Validation**: Verify `dictionary_attached` is present before publishing to avoid voiding the candidate.  

Current observations and environment feedback always override this skill.