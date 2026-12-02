# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by executing the tuning station processing when the `activated_joint` is available in the starting stock.

## Possible Strategies
1. Directly run the `tune_unit` tool using the pre-supplied `activated_joint` as input.
2. Validate the output via `inspect` before submission to ensure all prerequisites are met.

## Retrieved Lessons
- **product-delivery-validation-schema**: Confirms that the `output:tune_unit` must be explicitly present in `available_outputs` for submission.
- **dependency-w11-r10**: Validates that the `activated_joint` is available in the starting stock, eliminating the need for additional processing steps.

## Execution Checklist
1. **Run the tuning station**: Execute `tune_unit` to generate `output:tune_unit` using the available `activated_joint`.
2. **Verify output presence**: Use `inspect` to confirm `output:tune_unit` is in `available_outputs`.
3. **Submit the product**: Use `finish_work_order` to submit the completed product for acceptance.

## Cautions
- No additional processing steps are required as the starting stock provides the sole required input for `tune_unit`.
- Ensure `inspect` is called before submission to verify all outputs are present and no prerequisites are missing.
- The `finish_work_order` tool must be used when the product meets the target specifications.