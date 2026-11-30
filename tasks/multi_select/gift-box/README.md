# Gift-box packing across twelve stores

**GB01** · [Training histories](../../../gift_box_env/data/GB01/public/training/trajectories.jsonl) · [Held-out cases](../../../gift_box_env/data/GB01/public/test/questions.jsonl) · [Protocol](../../../multi_select/README.md) · [Grader](../../../gift_box_env/core.py) · [Native package](../../../gift_box_env/)

For the single-response [multi-select benchmark](../../../multi_select/README.md), run `python -m multi_select messages GB01 Q01` from the repository root. The interactive environment below provides the original trajectories.

The suite has 12 fictional gift shops, 240 recorded training episodes and 144 held-out orders. Each shop follows its own fixed policy. For each new order, the agent selects from eight shelf items, packs one unit per call and seals the box within 12 calls. A delivery succeeds when the quantities in the sealed box exactly match that shop's policy for the order.

Each saved training step has an integer `observation.reward`. The first pack of each required item earns 1. Extra units, other items, invalid calls and sealing earn 0. A failed box can still contain rewarded steps. The terminal `task_success` grades the exact box. Live observations hide both scores.

## Run an episode

Run these commands from the repository root with Python 3.10 or later. The environment uses the standard library and runs offline. Commands default to GB01. Put `--instance` before the subcommand to select a different store.

```sh
python -B -m gift_box_env instances
python -B -m gift_box_env --instance GB03 show Q01
python -B -m gift_box_env --instance GB03 play Q01 --condition direct20
```

`play` starts an empty box, prints the system and user messages, then accepts one JSON action per input line. For example, `{"tool":"pack","arguments":{"item":"a"}}` adds one unit of item `a`. The call `{"tool":"seal","arguments":{}}` closes the box. Each observation contains the box, remaining budget and session status.

Use `messages` to render an execution prompt. The `direct` condition supplies the order and public interface. `direct20` adds the store's 20 training records, `given_rules` adds the store's complete policy, and `skill` takes a Markdown file supplied via `--skill-file`. Use `induce` to render the training prompt for all 20 records or for one named record.

```sh
python -B -m gift_box_env --instance GB03 messages Q01 --condition given_rules
python -B -m gift_box_env --instance GB03 induce --trace R01
python -B -m gift_box_env --instance GB03 messages Q01 --condition skill --skill-file SKILL.md
```

## Source and data

| Path | Contents |
| --- | --- |
| `core.py` | Session state, tool calls, rule evaluation and exact-quantity grading |
| `dataset.py`, `prompts/` | Frozen-data readers and English prompts for execution and induction |
| `design.py`, `build.py` | The six store pairs, rule definitions and deterministic generation of training replays and held-out fixtures |
| `verify.py` | Replay, rule-recovery, scoring and cross-store checks |
| `data/GB*/public/` | Training trajectories and held-out initial observations |
| `data/GB*/private/` | Published author fixtures containing the policy and answer key for each store |

For blind evaluation, give the model the messages rendered for its condition. The interactive evaluation runners save each step's private `reward` and cumulative `points` beside the public event. For the terminal grade, call `core.grade(session, expected_items)` with the list for that case from the store's `private/answers.json`. The grader reports success, missing units and extra units.

## The six store pairs

Each store uses the same five order attributes, eight stock items, tools and scoring. Tea (`a`) and cookies (`b`) go in every box. The brand sticker (`x`) and coaster (`y`) stay on the shelf. The following table describes the author policies. The complete conditions for all four optional items are in each store's private policy file. The standard public prompts identify the items and order attributes. Only the given-rules condition presents the current store's policy.

| Stores | Same order at the two stores | Difference in final contents |
| --- | --- | --- |
| GB01 / GB02 | Birthday order by a nonmember | GB01 includes the birthday card. GB02 reserves it for member birthdays. |
| GB03 / GB04 | Exactly one of member or first order is true | GB03 gives a sample for either qualification. GB04 requires both. Qualifying twice still gives one sample. |
| GB05 / GB06 | Birthday on a first purchase | Both give a first-order sample. GB05 adds the birthday card. GB06 gives birthday cards on repeat orders only. |
| GB07 / GB08 | Gift wrapping and courier delivery | Both add cushioning. GB07 adds the ribbon as well. GB08 uses ribbons on wrapped pickup orders only. |
| GB09 / GB10 | Gift wrapping and pickup | GB10 adds cushioning for all gift-wrapped boxes as well as courier boxes. GB09 adds it for courier delivery only. |
| GB11 / GB12 | Gift wrapping and courier delivery | GB11 adds ribbon only. GB12 adds cushioning only. The box contains the same number of units at both stores. |

| Store | Birthday card | Tasting sample | Decorative ribbon | Extra cushioning |
| --- | --- | --- | --- | --- |
| GB01 | Birthday | Member and first order | Gift wrap | Courier |
| GB02 | Member birthday | Member and first order | Gift wrap | Courier |
| GB03 | Gift-wrapped birthday | Member or first order | Gift-wrapped pickup | Gift-wrapped courier |
| GB04 | Gift-wrapped birthday | Member and first order | Gift-wrapped pickup | Gift-wrapped courier |
| GB05 | Birthday | First order | Gift wrap or birthday | Gift-wrapped courier |
| GB06 | Returning customer's birthday | First order | Gift wrap or birthday | Gift-wrapped courier |
| GB07 | Member birthday | Returning member | Gift wrap | Courier |
| GB08 | Member birthday | Returning member | Gift-wrapped pickup | Courier |
| GB09 | Gift-wrapped birthday | Member | Gift-wrapped member order | Courier |
| GB10 | Gift-wrapped birthday | Member | Gift-wrapped member order | Courier or gift wrap |
| GB11 | Returning customer's birthday | Member or first order | Gift wrap | Courier without gift wrap |
| GB12 | Returning customer's birthday | Member or first order | Gift-wrapped pickup | Courier |

Every pair shares its twelve public test observations byte for byte. Six anchor orders (Q02, Q03, Q06, Q09, Q10 and Q11) are identical at the same IDs across all twelve stores. The answers to these six orders distinguish all twelve policies. Each store has held-out single-attribute contrasts for the card, sample, ribbon and cushioning. For example, GB11 and GB12 expose the same Q07 order. GB11 delivers `abe` and GB12 delivers `abf`.

All stores train on the same ten profiles, with one successful and one unsuccessful replay per profile. Each successful box gives one exact label for every item. Two failures per store add only the sticker, two add only the coaster, two add another unneeded item, and four omit one unit. Held-out profiles are disjoint from these ten. Training prompts and skills are store-local. Use the store and case ID together to identify a scored delivery.

## Rebuild and verify

The first command verifies the checked-in release. The next two rebuild all twelve stores into a new directory and verify that copy. For a single store, pass `--instance GB03` to the builder in place of `--suite`, then run `verify` on its output directory.

```sh
python -B -m gift_box_env verify-suite
python -B -m gift_box_env.build --suite --out gift-suite-rebuilt
python -B -m gift_box_env --data gift-suite-rebuilt verify-suite
```

The verifier replays the recorded actions and recovers each item's rule from successful training boxes across all 112 Boolean functions of up to two order attributes. It then checks the recovered rules against the author fixtures, tries all 256 item subsets on every held-out order, and exercises duplicate units and the call budget.
