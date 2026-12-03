

### Plan backward from the acceptance artifacts
Read the requested deliverable and `required_output` together. If a tool's `produces` field matches `required_output`, include that exact artifact in the plan. If the label describes a composite deliverable with no direct producer, identify every component artifact required by the work order. Trace each required artifact backward through its producer and prerequisites, stopping at confirmed stock. Do not repeat completed operations, run unrelated branches, or infer a dependency merely from execution order. Check that the missing steps fit the remaining work units and calls, reserving one call for submission. Run one missing operation at a time only when all its inputs are confirmed. Treat each receipt's `available_outputs`, when present, as the complete current inventory.

### Gate submission on confirmed inventory
Immediately before calling the specified submission tool, verify that every acceptance artifact is present in the latest confirmed inventory, using starting stock if no receipt has updated it. A successful operation, a related intermediate, or one finished component of a composite deliverable is not enough. If any artifact is missing, continue with its next legal prerequisite while the order is open and resources allow. Never use terminal submission to test readiness.

### Skip unnecessary calls
Inspect only if the confirmed state does not determine the next action. Once the confirmed inventory contains every acceptance artifact, call the specified submission tool directly without another inspection or optional processing.

### Follow the required downstream branches
Use `wall_network` to trace `room_boundaries` for `floor_slabs` or to build `wall_footprints` for the wall branch. Resolving `door_positions` does not require `wall_solids`.
