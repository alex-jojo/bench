"""Route training verification calls across matching local writer replicas."""
import math
import os
import random
import threading
import time
from urllib.request import urlopen


def metric_score(port, model):
    values = {}
    with urlopen(f'http://127.0.0.1:{port}/metrics', timeout=1) as response:
        for line in response.read().decode().splitlines():
            name, _, labels = line.partition('{')
            if name.startswith('vllm:') and f'model_name="{model}"' in labels:
                if name in ('vllm:num_requests_running', 'vllm:num_requests_waiting', 'vllm:kv_cache_usage_perc'):
                    values[name] = float(line.rsplit(None, 1)[1])
    return (values['vllm:num_requests_running'] + 2 * values['vllm:num_requests_waiting']
            + 4 * values['vllm:kv_cache_usage_perc'])


def replay_factory(home, port, build, model):
    primary = build(home, port)
    config = os.environ.get('SKILLSTATE_REPLAY_POOL')
    if not config:
        return primary
    endpoints = dict(tuple(map(int, pair.split(':'))) for pair in config.split(','))
    if endpoints.get(home) != port or min(endpoints) < 1 or len(set(endpoints.values())) != len(endpoints):
        raise ValueError('Expected distinct training replicas including the home GPU and excluding GPU 0')
    factories = {home: primary}
    scores = {}
    refresh_at = 0.0
    lock = threading.Lock()

    def choose():
        nonlocal refresh_at
        with lock:
            if time.monotonic() >= refresh_at:
                scores.clear()
                for gpu, replica in endpoints.items():
                    try:
                        score = metric_score(replica, model)
                        if math.isfinite(score):
                            scores[gpu] = score
                    except (OSError, ValueError, KeyError):
                        continue
                refresh_at = time.monotonic() + 2
            if not scores:
                return primary
            gpu = min(scores, key=lambda g: (scores[g], random.random()))
            scores[gpu] += 1  # Account for dispatches since the last service snapshot.
            if gpu not in factories:
                factories[gpu] = build(gpu, endpoints[gpu])
            return factories[gpu]

    class RoutedWriter(primary):
        def __init__(self, folder):
            super().__init__(folder)
            self.attempt_folder = folder

        def generate(self, messages, budget, metadata, **kwargs):
            if metadata.get('phase') == 'verification':
                writer = choose()(self.attempt_folder)
                return writer.generate(messages, budget, metadata, **kwargs)
            return super().generate(messages, budget, metadata, **kwargs)

    return RoutedWriter
