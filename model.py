"""
Model module - Handles loading and inference for code auto-completion.
Uses DistilGPT2 for lightweight, fast predictions.
"""

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Global cache to avoid reloading
_model = None
_tokenizer = None


def load_model():
    """Load DistilGPT2 model and tokenizer (cached after first call)."""
    global _model, _tokenizer
    if _model is None:
        _tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
        _model = AutoModelForCausalLM.from_pretrained("distilgpt2")
        _model.eval()
        # Pad token setup
        if _tokenizer.pad_token is None:
            _tokenizer.pad_token = _tokenizer.eos_token
    return _model, _tokenizer


def predict_next_code(input_code: str, max_new_tokens: int = 64, temperature: float = 0.7, top_k: int = 50) -> str:
    """
    Predict the next lines of code given partial input.

    Args:
        input_code: The partial code snippet from the user.
        max_new_tokens: Max tokens to generate.
        temperature: Sampling temperature (higher = more creative).
        top_k: Top-K sampling parameter.

    Returns:
        The generated code continuation as a string.
    """
    model, tokenizer = load_model()

    # Encode the input to get the exact number of input tokens
    input_ids = tokenizer.encode(input_code, return_tensors="pt", truncation=True, max_length=512)
    input_length = input_ids.shape[1]

    with torch.no_grad():
        outputs = model.generate(
            input_ids,
            max_new_tokens=max_new_tokens,
            temperature=temperature,
            top_k=top_k,
            do_sample=True,
            pad_token_id=tokenizer.eos_token_id,
            repetition_penalty=1.2,
        )

    # Use token-level slicing to get ONLY the new tokens
    new_token_ids = outputs[0][input_length:]
    generated = tokenizer.decode(new_token_ids, skip_special_tokens=True)

    # Clean up: remove incomplete last line if it ends mid-word
    lines = generated.split("\n")
    if lines and not generated.endswith("\n"):
        # Keep the potentially incomplete last line — user can decide
        pass

    return generated.strip()
