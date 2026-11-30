# Single-file code review routing

**CO01** · [Training histories](../../../code_review_routing_pilot/data12_balanced/CO01/public/training20.jsonl) · [Held-out cases](../../../code_review_routing_pilot/data12_balanced/CO01/public/test12.jsonl) · [Protocol](../../../skill_experiments/bool_protocol.py) · [Grader](../../../code_review_routing_pilot/episode.py) · [Native package](../../../code_review_routing_pilot/)

Use the balanced edition and pass `--balanced` to the native CLI.

Run commands beginning with `python episode.py` or `python build*.py` from `code_review_routing_pilot/`.

For the four-team balanced benchmark, run `python -m code_review_routing_pilot.episode prompt CO01 Q01 --balanced --condition given_rules`. This condition supplies the original ordered English rules. The balanced model returns `{"label":"<one exact team>"}`. Score that response with the same `--balanced` switch. For this balanced suite, `--profile minimal` shortens the policy-family description and retains the common prompt layout.

Each pull request changes one file. Given its path and four teams, submit the team that owns the file. Each fictional repository has a hidden `CODEOWNERS` configuration. The last matching line assigns the owner, and the first `*` line supplies the default.

## Mixed rules (v2)

Select `data12_mixed/` with `--mixed`. The 12 repositories contain 240 training submissions and 144 test cases. The six Boolean facts encode payments (`a`), tests (`b`), generated files (`c`), v2 (`d`), models (`e`) and Python (`f`). Adjacent letters mean AND, and `∨` means OR. Evaluate the conditions from left to right. Core owns a file when all three conditions fail.

| Instance | First | Second | Third |
|---|---|---|---|
| CO01 | `af` → Payments | `bd` → Quality | `ce` → SDK Tooling |
| CO02 | `bf` → Quality | `cd` → SDK Tooling | `ae` → Payments |
| CO03 | `adf` → Payments | `be` → Quality | `c` → SDK Tooling |
| CO04 | `cef` → SDK Tooling | `a` → Payments | `bd` → Quality |
| CO05 | `bdf` → Quality | `ce` → SDK Tooling | `a` → Payments |
| CO06 | `af` → Payments | `bd` → Quality | `c ∨ e` → SDK Tooling |
| CO07 | `bdf` → Quality | `a` → Payments | `c ∨ e` → SDK Tooling |
| CO08 | `cef` → SDK Tooling | `b ∨ d` → Quality | `a` → Payments |
| CO09 | `a(d ∨ f)` → Payments | `be` → Quality | `c` → SDK Tooling |
| CO10 | `b(d ∨ e)` → Quality | `af` → Payments | `c` → SDK Tooling |
| CO11 | `bf` → Quality | `c ∨ (de)` → SDK Tooling | `a` → Payments |
| CO12 | `c(e ∨ f)` → SDK Tooling | `bd` → Quality | `a` → Payments |

In CO09, Payments owns payment files that use v2 or Python. In CO11, SDK Tooling owns generated files and handwritten v2 models after the higher-priority Python test rule has been applied. The compiler writes alternatives for the same OR rule on adjacent CODEOWNERS lines with the same team.

Each team owns three test cases per repository. Training contains ten correct and ten incorrect submissions. The feedback uniquely identifies each repository's policy within 155,520 candidates, including `x(y ∨ z)` and `(xy) ∨ z`.

Both sides of each OR have independent test witnesses. In CO11, generation alone routes Q01 to SDK Tooling, and a handwritten v2 model routes Q11 there. The suite reuses 39 distinct paths, each with different owners across repositories. The best fixed answer per path scores 56/144 (38.9%) in hindsight.

### Model input

`python episode.py prompt` returns the system and user messages. The system specifies one submission of `{"team":"<one listed team>"}`. The initial observation gives the task, path and four options. [CO01 Q01](../../../code_review_routing_pilot/CO01_Q01_direct20_prompt.txt) shows the full prompt with all 20 historical submissions.

- `direct` supplies the public structure and current file.
- `direct20` also supplies each historical path, submitted team and correctness flag. A failure only excludes the submitted team for that path.
- `given_rules` supplies the repository's CODEOWNERS and its last-match semantics.

All three use `--profile public-structure` by default. It discloses the six path facts, condition shapes, priority, fallback and feedback semantics. For a learned skill, use `--skill-file`. Retrieval and SkillPyramid supply case-specific material. `--profile minimal` reproduces the earlier setting. `show` prints the observation and `score` checks the response.

```shell
python episode.py prompt CO01 Q01 --condition direct
python episode.py prompt CO01 Q01 --condition direct20
python episode.py prompt CO09 Q01 --condition given_rules --profile public-structure
python episode.py prompt CO01 Q01 --condition qwen_twenty --skill-file runs/CO01/qwen_twenty/SKILL.md
python episode.py show CO11 Q01 --condition direct20 --mixed
python build_mixed.py
```

## Paired rules (v1)

Select `data12/` with `--suite12`. Omitting both suite flags on `show` or `score` selects the two-repository pilot in `data/`. Each twelve-repository suite independently numbers its 240 histories and 144 tests.

## Twelve-repository design

Pair the three specialist teams' anchors (payments, tests, generated files) with one distinct qualifier (version, component, language). Six pairings and six priority orders yield 36 policies. The suite uses 12, with Core as the fallback.

`suite12_design.json` lists the policies and test combinations. Read each decimal combination as a six-bit `abcdef` vector. Every repository tests all three pairwise priority conflicts, at least two one-fact flips in different fields and three cases per team. The broader search over 51,840 candidates also varies label assignment. The histories identify a unique policy between records 7 and 11.

The 144 cases use 27 paths. Every path has at least two owners across repositories. `sdk/src/payments/v1/generated/codecs/refund_codec.py` occurs in all twelve, split equally among Payments, SDK Tooling and Core. The public question for a given path is identical across repositories.

Choosing the best fixed team for each path after seeing the answers scores 53/144 (36.8%). A tests–payments–generated–core directory heuristic scores 52/144 (36.1%). A uniform guess has an expected accuracy of 25%. These are calculations on the fixtures.

Run these commands from the environment directory to inspect or rebuild the paired suite.

```shell
python episode.py show CO12 Q01 --condition direct20 --suite12
python episode.py show CO01 Q01 --condition given_rules --suite12
python build.py --suite12
```

## Two-repository example

Both Q01 cases use `sdk/tests/payments/v2/custom/models/test_refund.py`. CO01 routes Python payments files to Payments first. CO02 routes Python tests to Quality first. In Q02 both route `sdk/src/payments/v1/custom/models/refund.py` to Payments.

## Visible path facts

| Fact | True | False |
| --- | --- | --- |
| a | `payments/` | `orders/` |
| b | `tests/` | `src/` |
| c | `generated/` | `custom/` |
| d | `v2/` | `v1/` |
| e | `models/` | `codecs/` |
| f | `.py` | `.ts` |

The fictional SDK layout has one renderable path per combination. Both repositories share the renderer and option order.

## Pilot policies

The following lists run from highest to lowest priority. CODEOWNERS writes them in reverse order after the default.

- CO01: `af` → Payments, `bd` → Quality, `ce` → SDK Tooling, otherwise Core.
- CO02: `bf` → Quality, `cd` → SDK Tooling, `ae` → Payments, otherwise Core.

## Run the pilot

Each repository has 20 synthetic submissions with ten successes. The two repositories use the same twelve test paths and three cases per team. Training and test paths have distinct bit patterns within each repository. Instance and case IDs locate the files. Each model call receives an independent observation.

Run from this directory with Python 3.10 or later and the standard library.

```shell
python episode.py show CO01 Q01 --condition direct
python episode.py show CO01 Q01 --condition direct20
python episode.py show CO01 Q01 --condition given_rules
python episode.py score CO01 Q01 --answer '{"team":"@example/payments"}'
```

The scorer returns `valid` and `correct`. Retain the original model answer to distinguish a wrong owner from invalid JSON.

`python build.py` rebuilds both pilot datasets. It enumerates three ordered predicates using each of the six facts once, with one-to-three-fact singleton, AND or OR conditions and four distinct team assignments. The published histories reduce the 51,840 candidates to a policy equivalent on all 64 paths by the eighth record in both pilots. The author validation files record the surviving counts.

## Pilot interpretation

Ten of twelve shared paths change owner across repositories. The hindsight path-only ceiling is 14/24, the directory heuristic scores 13/24 and a constant team scores 6/24. These scores characterize the fixtures.

The pilot uses a fixed directory depth and naming pattern. Tests of transfer to a different layout would need new renderings and renewed checks of actual file matches and history identifiability.

## Sources

GitHub documents rule order, branch selection and multiple owners. Grafana has real file-level exceptions in test directories. [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners#codeowners-syntax) · [Grafana configuration](https://github.com/grafana/grafana/blob/main/.github/CODEOWNERS)

SWE-bench records real repository paths, base commits and patches. Astropy #12907 changes a module and its tests. The benchmark here uses synthetic teams and paths. SkillsBench describes paired skill evaluations and deterministic grading. [SWE-bench datasets](https://www.swebench.com/SWE-bench/guides/datasets/) · [Astropy change](https://github.com/astropy/astropy/pull/12907/files) · [SkillsBench](https://arxiv.org/abs/2602.12670)
