import os

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

MODEL_NAME = os.getenv("MISTRAL_MODEL", "mistralai/Mistral-7B-Instruct-v0.2")

# Attempt to load the model once at import time. If the weights are not available
# (e.g. in a testing environment without downloads), ``_model`` and ``_tokenizer``
# remain ``None`` and ``generate`` will return an empty string.
try:  # pragma: no cover - heavy initialization
    _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, local_files_only=True)
    _model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        device_map="auto",
        torch_dtype=torch.float16,
        local_files_only=True,
    )
except Exception:  # pragma: no cover - allow tests without the weights
    _tokenizer = None  # type: ignore
    _model = None  # type: ignore


def generate(prompt: str, max_tokens: int = 512) -> str:
    """Generate a response from the Mistral model.

    If the model failed to load, returns an empty string.
    """
    if _model is None or _tokenizer is None:
        return ""

    inputs = _tokenizer(prompt, return_tensors="pt").to(_model.device)
    input_length = inputs["input_ids"].shape[-1]
    output_ids = _model.generate(**inputs, max_new_tokens=max_tokens)
    new_tokens = output_ids[0, input_length:]
    result = _tokenizer.decode(new_tokens, skip_special_tokens=True)
    return result.strip()
