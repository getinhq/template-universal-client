# Provider-Agnostic Wrapper

## Objective
Vendor lock-in is a risk. You don't want to rewrite your entire application when you switch from OpenAI to Anthropic. Create a Python class `UniversalLLM` that uses **LiteLLM** to abstract away provider differences. 

The class must accept a model name (e.g., 'gpt-4o' or 'claude-3-opus') and a prompt string. It must normalize the response format so that your app receives the exact same dictionary structure for the content and token usage, regardless of the backend provider.

## Instructions
1. Open `client.py`.
2. Implement the `generate(model, prompt)` function.
3. Use `litellm.completion(model=..., messages=[...])` inside the function.
4. Unpack the response from LiteLLM and return a strictly formatted dictionary matching the docstring exactly.
5. Run tests using `pytest`.

## Setup
```bash
pip install -r requirements.txt
```

## Running Tests
```bash
pytest test_client.py
```
