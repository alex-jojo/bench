

### Plan backward from the requested outputs
Start with the named output for a local order or the full acceptance set for a product or delivery order. Trace each missing output through its producer's verified prerequisites, including independent setup branches. Stop tracing when an output is already available. Deduplicate the remaining operations and run them in prerequisite order. Skip any station outside this plan, even if it would be legal to run. If a successful operation produces an output outside the plan, recheck the plan before continuing.

### Verify prerequisites before processing
Before each processing call, verify that every required input is currently available and that the operation has not already been completed. A tool description that names only an output leaves its inputs unknown; it does not mean there are none. Use the applicable workflow rules, read-only tool metadata, or conclusive evidence from the same rule set. A failure with several outputs absent does not identify the missing prerequisite, and a success does not prove that every output present was required. Do not guess from station names, tool order, or another station's success. If the rule remains unknown, ask for it or report the blocker instead of probing with an irreversible call.

### Submit only when the full target is confirmed
Compare confirmed inventory against the named local output or every output in the product or delivery acceptance rule. Partial progress, the success of the last station, and the expected call count are not evidence of readiness. Resolve any uncertainty about the acceptance rule without submitting: even a rejected submission ends the order. Once all required outputs are confirmed, call the specified submission tool immediately.

### Inspect only when it can change the next action
Track available outputs from starting stock and processing responses. Inspect only if the result can resolve a question about current stock, completed operations, or remaining resources that changes what to do next. Inspection does not reveal missing prerequisite or acceptance rules.
