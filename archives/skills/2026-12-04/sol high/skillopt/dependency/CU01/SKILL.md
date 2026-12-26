

### Verify each install before acting
Before calling an installation tool, confirm that its output is still missing and every prerequisite is ready. Tool descriptions that name outputs and inspection receipts that list inventory do not establish dependency rules. A prior success under the same rules shows that the prior state was sufficient; it does not identify which outputs were necessary or show that a smaller ready set is sufficient. If you cannot verify the next required install, seek clarification or report the blocker instead of testing a guess on the only image.

### Plan backward from missing requested outputs
Trace prerequisites recursively using applicable rules or reliable evidence. Stop tracing a branch as soon as its output is already ready, whether supplied in `starting_stock` or installed during the order. Plan only the missing installations on those branches, in prerequisite order.

### Submit as soon as all requested outputs are ready
Check the exact `required_output` list against `starting_stock` before the first action and against the latest confirmed `available_outputs` after each successful install. Once every requested output is ready, call `submit_installation` next. Reserve a call for submission; do not install extra components or chase a progress score. Inspect only when the current state is uncertain and the result could change the next action.

### Budget work units and calls separately
For `N` distinct remaining installations, budget `N` work units and `N + 1` calls, including submission. Any necessary inspection adds one call but consumes no work units.
