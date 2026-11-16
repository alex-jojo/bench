# PR01 Independent checks interface

Infer the company's applicability policy and complete all applicable checks for the new supplier application.

The applicability policy is fixed across all applications. Whether a check applies depends only on the five public attributes above, using at most two of them. It does not depend on application IDs, material IDs, supplier names, action order or other checks' results. This constraint does not specify the applicability conditions. Infer them from stepwise training feedback and apply them to new applications.

Public business attributes:

- `settlement_region`：["domestic", "overseas"]
- `settlement_channel`：["direct", "platform"]
- `data_access`：["none", "anonymous", "personal"]
- `onsite_service`：[false, true]
- `supplier_tier`：["standard", "premium"]

Submit one JSON object with tool and arguments per turn. All checks are available initially in any order.
Each inspect call returns the material facts, finding and evidence ID. It does not reveal applicability. Repeating the check returns the same result.

Each independent episode allows 12 calls, including submission and invalid calls. You may submit on the final call. If you have not submitted by then, the budget expires.

Training trajectories show stepwise feedback: the first successful inspection of an applicable check earns one point. Repeated, inapplicable or failed checks earn zero.
An inspection that reveals a defect can still earn a point. Submission earns no points. The number of applicable checks may vary across applications.

Report only checks you consider applicable. The finding and evidence_id must come from tool results in this episode.
Set decision=approve if every applicable finding is consistent. Otherwise set decision=request_changes.
After finding a defect, complete all remaining applicable checks. A correct decision to request changes also counts as task success.

The initial test message and tool responses hide process rewards, the number and set of applicable checks and final correctness.
The submission acknowledgement confirms receipt of the report only.

See tools.json for the shared tool schema. Use only training/ for training experience. At test time read one independent question from test/.
Exclude test questions when deriving skills.
