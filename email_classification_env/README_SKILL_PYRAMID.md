# Mail SkillPyramid baseline

Uses upstream commit `a0284bda729284c843f0caaba412bfca2d445947` without modifying
upstream algorithms or prompts. Source: <https://github.com/xiongyuaay/skill_pyramid>.

The user selected a frozen test pyramid, with native per-email two-stage creation.
This differs from upstream's optional online self-evolution; test outcomes never
update the pyramid. It is not a single offline skill shared by all test emails.

1. Give each of the unchanged 20 explicitly synthetic correct actor trajectories
   to native `SkillOptimizer.optimize(success=True)` with an empty task draft.
   Preserve the native optimizer's default retry policy and every raw response.
2. Pass the resulting 20 nonempty skills to native `build_pyramid()` using the
   upstream-supported BM25 backend and the example configuration's round limits.
3. Freeze all pyramid file hashes before loading test emails or author labels.
4. For each of the same 30 natural emails, call native `skill_create()` with the
   public task instruction, complete initial observation, and submit_priority
   action space. Native framework construction and detail instantiation make
   two model calls. Retrieval/query, six-full-seed cap, content cap, parsing and
   normalization remain upstream behavior; no hand-authored classification rules.
5. Give that first generated skill to the existing one-step classifier. It makes
   one classification call and at most one environment submission. No test-time
   skill correction, retry, persistence into the pyramid, or feedback learning.

The model transport factory is injected to use Qwen3-4B native thinking,
temperature 0.6, top_p 0.95, backend top_k20 and output budget4096 consistently
with the existing benchmark. All requests/raw responses/reasoning/final text are
recorded. HTTP retries are disabled; upstream algorithm-level retries/fallbacks
are retained and observable. Incomplete native thinking is never an action.
Full requests are checked against context16384 before dispatch; inputs are not
silently truncated by this adapter. Upstream's own skill-content cap remains.

Synthetic provenance is explicit even though upstream's generic successful
trajectory prompt says "actual". True policy, author feature tables, and
identifiability certificates are never induction inputs. Labels are used only
to validate the supplied successful demonstrations and score held-out decisions.

Code stays under `/home/chenzhipeng/cll/bench`; run artifacts go through
`bench/results` into `/media/chenzhipeng/cll/email_classification_env/bench_runs`.
Use existing `cll` Anaconda environment and GPU8 service. The upstream package
declares Python>=3.11; source syntax/imports and adapter integration checks pass
in existing Python3.10.20 without editing package metadata or creating a venv.
Only missing pure-Python dependency `tenacity` was added. The package is imported
from its checkout, not installed using an ignored Python-version requirement.

```bash
PYTHONPATH="$PWD/skill_pyramid:$PWD/email_classification_env" \
 /home/chenzhipeng/anaconda3/envs/cll/bin/python -m unittest \
 email_classification_env/test_mail_skill_pyramid.py

/home/chenzhipeng/anaconda3/envs/cll/bin/python \
 email_classification_env/run_mail_skill_pyramid.py \
 --upstream "$PWD/skill_pyramid" \
 --training "$PWD/data/natural_synthetic20_v2/trajectories.jsonl" \
 --data "$PWD/data/natural_mail_v1" \
 --out "$PWD/results/skill_pyramid_natural_synthetic20_v2_thinking_20261102_v1"
```

Do not relaunch an existing run directory. Retain first outputs and native
failure/fallback records. Report construction cost separately from the normal
90 test-time calls (two skill-generation calls plus one classification per case).
BM25/keyword tokenization is unchanged; this can limit Chinese semantic recall.

The first actual H01 response exposed an upstream parser issue: a valid labelled
skill whose CONTENT contains a submit_priority JSON example is parsed as that
embedded action object, silently dropping the skill. A narrow runtime guard
routes labelled NAME/CONTENT blocks to upstream's existing plain-text parser.
The source checkout is unchanged; algorithm prompts, output text, and rules are
not rewritten. The failed v1 run is preserved, and v2 reuses that first response
without a new H01 model call. `REUSED_CALLS.json` records prior-call provenance.

The driver is an exact-reproduction script: training/test hashes are pinned in
the source. The referenced datasets and generated results are external inputs,
not included in Git. The example paths above refer to the original server.
Choose a new output directory and inspect existing PROGRESS.json before any
explicitly requested experiment run; this document does not assert a live PID.

`audit_mail_skill_pyramid.py RUN_DIR` verifies saved artifacts offline.
`finalize_mail_skill_pyramid.py RUN_DIR DRIVER_PID` waits for a specified driver,
runs that audit, writes REPORT.md/LOCAL_AUDIT.json, and creates an `_audited.zip`
plus sibling `.READY.json`. These tools make zero model calls. Preserve the
original driver archive separately. The offline adapter tests require the pinned
submodule and its dependencies, but do not require these external datasets.
