"""Dense skill retrieval with the local Qwen3 embedding checkpoint."""
from pathlib import Path


WEIGHTS = Path("/media/public/models/huggingface/Qwen/Qwen3-Embedding-0.6B")
INSTRUCTION = "Retrieve training examples that help solve the current task under the same instance's rules."
POOLING = "last non-padding token, L2 normalized, cosine"


class QwenEncoder:
    def __init__(self, weights=WEIGHTS, threads=2):
        import torch
        from transformers import AutoModel, AutoTokenizer
        torch.set_num_threads(threads)
        self.tokenizer = AutoTokenizer.from_pretrained(weights, local_files_only=True, padding_side="left")
        self.model = AutoModel.from_pretrained(weights, local_files_only=True, torch_dtype=torch.float32).eval()
        if self.model.config.model_type != "qwen3" or self.model.config.hidden_size != 1024:
            raise ValueError("Expected Qwen3-Embedding-0.6B")

    def encode_queries(self, texts):
        return self.encode([f"Instruct: {INSTRUCTION}\nQuery:{text}" for text in texts])

    def encode(self, texts):
        import torch
        vectors = []
        with torch.inference_mode():
            for i in range(0, len(texts), 2):
                tokens = self.tokenizer(texts[i:i + 2], padding=True, truncation=False, return_tensors="pt")
                if tokens.input_ids.size(1) > self.model.config.max_position_embeddings:
                    raise ValueError("Skill retrieval input exceeds the model context")
                hidden = self.model(**tokens, use_cache=False).last_hidden_state[:, -1].float()
                if not torch.isfinite(hidden).all() or (hidden.norm(dim=1) == 0).any():
                    raise ValueError("Invalid Qwen embedding")
                vectors.append(torch.nn.functional.normalize(hidden, dim=1))
        return torch.cat(vectors)
