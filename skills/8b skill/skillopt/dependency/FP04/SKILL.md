

Before using the publish tool, verify that the required_output is in the available_outputs. If not, perform the processing step that generates it.

For each task, identify the required_output and ensure that the corresponding processing tool is called to generate it before submission.

## Wall Preparation Sequence
Process wall axes, split intersections, and weld endpoints in that order to create a coherent wall network before tracing rooms.

If required_output is 'walls_with_openings', perform 'cut_openings' before publishing.
