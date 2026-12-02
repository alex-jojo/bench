

Before attempting any processing, verify that all required inputs are available in available_outputs. If a processing step's prerequisite is missing, infer it from starting_stock and acceptance rules before attempting the step.

Use the inspect tool to infer required processing steps from available_outputs and episode_completed_operations. Always inspect starting_stock first to identify available outputs and required inputs before executing processing steps.

Only proceed with submission when all required outputs from acceptance rules are present in available_outputs.
