

## Inventory Verification
Always use the `inspect` tool before publishing to confirm the required output is present in available_outputs. Publication must only occur when the deliverable is explicitly listed in the confirmed inventory.

## Step Completion Guarantee
Never skip processing steps that produce the required output. If the deliverable is not in available_outputs, perform the missing operations to generate it, even if they appear redundant.

## Single-Use Execution
Execute each processing operation exactly once in dependency-ordered sequences to avoid voiding the candidate and ensure optimal work unit usage.

## Core Processing Sequence
Always process wall axes by first splitting intersections (`split_intersections`) to create `split_axes`, then welding endpoints (`weld_endpoints`) to form a connected `wall_network`.
