# CO01 code review routing

Route the file to the first matching owner.

1. **`@example/payments`** owns Python files in the `payments` module under either `sdk/src/` or `sdk/tests/` (`a AND f`).
2. **`@example/quality`** owns files under `sdk/tests/` with a directory component named `v2` (`b AND d`).
3. **`@example/sdk-tooling`** owns remaining paths containing both a `generated` directory and a `models` directory (`c AND e`).
4. Route everything else to **`@example/core`**.

H07 sends a v2 payments Python test to payments ahead of quality. H08 sends a v2 test in generated/models to quality ahead of tooling. For the third rule, H04 rejects core for a generated model outside tests. H10 confirms core for a generated codec and H05 confirms core for a custom model. Taken together with the distinct-owner constraint, these cases identify tooling for the conjunction. H02 and H15 also confirm that the payments module alone does not determine ownership.
