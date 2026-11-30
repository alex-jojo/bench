# Offline integration of Qwen20 skills

Use `python -B -m offline_skill_pyramid.mail` for mail construction and evaluation. `check` verifies 144 questions and the seeds for MX01–MX12. `run` invokes native `skill_create` for each question. See the [mail guide](../../tasks/boolean/email-priority/README.md) for seed sources.

All benchmark SkillPyramid runners use the same offline builder, `skill_pyramid.api.build_pyramid`. This includes Boolean, state prediction, dependency, both multi-select protocols (GB, PR, MR and OL), and the standalone Gift, Checkout, Mail, Puzzle, supplier review and Workflow runners. Each benchmark builds from its instance's twenty training skills. Formal evaluation retrieves from the frozen tree with BM25 (top five) and calls native `skill_create` for the held-out case. The test case never updates the tree.

Each completed build writes `BUILD_RECEIPT.json` with the entry point, upstream and named-MERGE backport revisions, BM25 backend, configured round limit (three by default), seed and tree hashes, and the node count and counts by materialized layer. Per-instance results include a `pyramid_build` summary or an entry in `pyramid_builds`. Earlier CLI A–D trees and scores belong to their original protocol. Use a fresh run directory for the API comparison and the original benchmark revision to replay an archived CLI run.

The generic bridge supports `mail_mixed`, `puzzle`, `pr01_suite` and `workflow_dependency`. Each of their twelve instances integrates its own twenty existing skills.

Integration runs without environment interaction, online updates or test-driven generation. The native Relation Analyzer and Builder use model calls. `prepare` and `preflight` use the CPU only.

A separate source plan selects `individual_skills/Hxx.md` or `Rxx.md` for shared runs and `individual/Rxx.md` for Workflow. All twenty must pass raw-response termination, first-output, `final.txt`, bundle and frozen hash checks. Incomplete sets are marked unavailable. Choose `--include-legacy` explicitly to include `ready_legacy` groups.

Each original is copied to `originals` and wrapped at `collection/L0/<trace>/SKILL.md` with a unique name and its first heading as the description. The original bytes form the suffix of the wrapped file. The upstream loader trims outer whitespace when it reads the body.

`run` calls upstream `build_pyramid` at `a0284bda729284c843f0caaba412bfca2d445947` with BM25 and the native relation prompt. The model factory uses `RecordedModel` to capture the request, first raw response, reasoning, final text, budgets and physical GPU identity. Defaults are a 32K context, 16K output, thinking enabled, temperature 0.6, top-p 0.95 and top-k 20. Uncertain calls stop dispatch. `NATIVE_RESULT.json` records groups, rewrites, repairs and skipped results.

BM25 reads the first 1,600 characters of each body. Initial relation analysis reads 6,000, and the Builder reads the full selected bodies. Preflight measures the initial Analyzer requests. Each later request is checked against its actual budget before dispatch.

Outputs include the native `L*/<skill>/` hierarchy, `NATIVE_RESULT.json`, `CONTEXT.txt` and `FROZEN.json`. `CONTEXT.txt` includes all generated skill bodies and references. Pass it as a fixed reference to `session.messages("skill", context)` for subsequent evaluation. The generic build/export command ends before `skill_create` or environment execution.

The API bridge includes the named-skill MERGE fix from revision `0f234fcf8c93f78a3478decb581d11f02deecc3e`. Each new build records the base and backport revisions under `implementation` in `NATIVE_RESULT.json`. MERGE actions report the candidate names, requested names, selected IDs, and dropped IDs. An invalid selection or an output collision skips the merge and records its reason.

Run from the repository root. Resolve `upstream`, `sources[].source_run` and `tokenizer` relative to their respective configuration files.

```bash
python -B -m offline_skill_pyramid prepare --config source_plan.json --out results/fresh_prepared
python -B -m offline_skill_pyramid preflight --prepared results/fresh_prepared --tokenizer storage/models/Qwen3-4B --receipt results/fresh_preflight.json
```

For an actual build, copy `runtime.example.json`, fill in the service address, physical GPU and UUID, and select a fresh output directory.

```bash
python -B -m offline_skill_pyramid run --prepared results/fresh_prepared --out results/fresh_build --runtime baselines/offline_skill_pyramid/runtime.local.json --groups mail_mixed/MX01
```

Run the CPU regression suite:

```bash
python -B -m unittest offline_skill_pyramid.tests -v
```

The tests use model stubs to check isolation, completeness and native calls.
