# Order checkout promotions

**OD01** · [Training histories](../../../storage/balanced_mail_order_en_v1/order/instances/OD01/training20/trajectories.jsonl) · [Held-out cases](../../../storage/balanced_mail_order_en_v1/order/instances/OD01/public/test12.jsonl) · [Protocol](../../../skill_experiments/bool_protocol.py) · [Grader](../../../order_checkout_env/environment.py) · [Native package](../../../order_checkout_env/)

The balanced suite reads the 20 records in each store's `training20/` directory.

OD01 through OD12 represent 12 fictional stores. Each store has 20 independent historical orders and 12 test orders. For each test order, select exactly one checkout outcome from the four options shown. Regular customers can earn promotional points.

From the benchmark root, inspect an order, print its full model input, or score an answer:

```bash
python -m order_checkout_env instances
python -m order_checkout_env show --instance OD01 --case Q01 --condition direct
python -m order_checkout_env messages --instance OD01 --case Q01 --condition direct20
python -m order_checkout_env show --instance OD01 --case Q01 --condition given_rules
python -m order_checkout_env submit --instance OD01 --case Q01 --label 'Free shipping'
python -B -m unittest discover -s order_checkout_env/tests -v
```

The balanced evaluation accepts one JSON object with a single `label` field containing the exact promotion name. The `messages` CLI and `python -m order_checkout_env.run_mail_style --show --store OD01 --case Q01 --condition given_rules` both render the shared Boolean evaluation messages.

Use a fresh session for each test order, including successive orders from the same store. Pass its messages to the model and submit the exact option text it returns:

```python
from order_checkout_env import OrderEnvironment

episode = OrderEnvironment("OD01", "Q01", condition="direct20")
messages = episode.messages()
# Replace this example label with the model's selected option.
feedback = episode.submit("Free shipping")
```

The environment and CLI require only the Python 3.10+ standard library. The English Direct runner reuses the local Qwen configuration and the two existing inference endpoints on GPUs 3 and 8. Once those endpoints are available, start a separate evaluation with a new output directory:

```bash
python -m order_checkout_env.run_direct --out results/order_direct_english_run01 --endpoints /path/to/endpoints.local.json
```

The endpoint file is a JSON array. Each entry supplies `base_url`, `gpu_index` and `gpu_uuid` for one locally configured service. Without an explicit file the runner uses local services on GPU 3 and GPU 8.

| Condition | Input |
| --- | --- |
| `direct` | Current order, task and options. |
| `direct20` | The current prompt plus 20 historical orders from the same store, each with its submitted option and correctness. |
| `given_rules` | The current prompt plus the store's complete ordered rules. |

Each history contains 10 correct and 10 incorrect submissions. An incorrect submission rules out only the selected option on that order. Every test session ends after one submission.

## Rules and data

The six factors are first order (a), membership (b), app order (c), merchandise subtotal of at least CNY 200 before discounts and excluding shipping (d), inclusion of a store-brand item (e), and weekend order (f). Zero completed prior orders makes this the first order. CNY 200 meets the threshold. Adjacent letters stand for conjunction. The vertical bar separates alternatives. Apply the first of three matching rules in the published order, or the default outcome if none match.

`data/suite.json` lists the instances. Under each store in `data/instances/`, `public/test12.jsonl` contains public questions and `public/training20.jsonl` contains historical submissions. The author policy and answer key live under `author/`. Case IDs are unique within a store. When explicitly given an original v1 dataset through `--data-dir`, the current environment renders its model inputs in English and can score its original labels for replay.

Training and test orders have disjoint six-bit factor combinations within each store. Each store has three test orders for each of the four outcomes. Its test orders exercise overlaps between every pair of ranked rules and at least two single-factor changes that flip the answer on different fields. Some visible orders recur across stores to test dependence on store-specific rules.
