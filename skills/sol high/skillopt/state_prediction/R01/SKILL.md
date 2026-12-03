

### Learn and apply conditional edits
Represent the map as a set of undirected tracks. On the map before the press, classify the button's assigned pair: direct if its track exists, otherwise indirect if a path connects the stations, otherwise disconnected. Use the before/after set difference to record the signed edit (add or remove a track) under `(button, relationship)` for this instance, even if the overall attempt failed. An unchanged map constrains the edit to adding a present track or removing an absent one; it does not establish a universal no-op. Do not borrow an edit from another relationship or instance. For a specified press, apply the matching edit once and return the complete map, preserving all other tracks. The edited track need not be the inspected pair.

### Plan to the exact goal within budget
When choosing presses, search known transitions for a shortest route to the exact goal. Recompute each button's relationship on every simulated map, even for repeated presses of the same button. Prune a state if its missing goal tracks plus its extra tracks exceed the presses left, since a press can fix at most one mismatch. If the counts are equal, every remaining press must fix a mismatch. On the last press, check all buttons for a known exact match before considering a probe. Replan after each observation and stop as soon as the full map matches the goal.

### Allow detours when the budget permits
Do not require every press to reduce the mismatch with the goal. Temporarily adding an extra track or removing a required track can change a later button's relationship and unlock the needed edit.

### Probe only when no known route fits
If action choice is allowed and no known route fits the remaining budget, compare unresolved button–relationship cases by the edits still consistent with the observations. Prefer a probe that could fix a needed track and, if it does not, leaves room for a feasible recovery route. If there is no room for a wrong press, rule out known incompatible effects and treat unresolved alternatives as uncertain rather than guaranteed.
