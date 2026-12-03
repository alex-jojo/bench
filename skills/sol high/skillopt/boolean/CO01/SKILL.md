

### Apply the current routing policy
Split the path on `/` and treat the last component as the filename. Check `payments` only in the module directory immediately after `sdk/src/` or `sdk/tests/`; check test status using the `sdk/tests/` prefix. Match `generated`, `v2`, and `models` as exact directory components at any depth, and check `.py` only as a filename suffix. When the current policy is available, apply its label mapping to the first true condition, or to the default if none is true. Do not infer ownership from team names or the file's apparent purpose.

### Infer missing rules from same-instance feedback
If the ordered conditions or label mapping are missing, enumerate or otherwise track all policies consistent with the known rules: three ordered conditions in the allowed syntax, each of the six facts used exactly once, and a different label for each condition and the default. Use only observations governed by the same policy. Keep candidates that predict every confirmed label and never predict a rejected label for its own observation. A rejection neither reveals the correct label nor excludes that label for other paths.

- **Use an all-false observation to constrain the default.** With the permitted positive-only conditions, an all-false fact vector always reaches the default. A confirmed label on such an observation fixes the default label.

### Check whether the target label is determined
Evaluate the target under every surviving policy. Treat the label as determined only if at least one candidate survives and all survivors agree. If none survive, recheck the path facts, policy constraints, and feedback scope. If survivors disagree, seek the missing policy or another labeled observation when possible, or report ambiguity if the format allows. If one label is required and candidates remain, prefer the label predicted by the most distinct surviving policies as a heuristic, not as confirmation.
