# pyrefly: ignore [missing-import]
import pytest
from unittest.mock import patch
from client import UniversalLLM

@patch('client.litellm.completion')
def test_universal_llm_normalization(mock_completion):
    # Setup mock response simulating LiteLLM's unified ModelResponse
    class MockMessage:
        content = "Hello from the LLM!"
    
    class MockChoice:
        message = MockMessage()
        
    class MockUsage:
        prompt_tokens = 5
        completion_tokens = 5
        total_tokens = 10
        
    class MockModelResponse:
        choices = [MockChoice()]
        usage = MockUsage()
        model = "gpt-4o"

    mock_completion.return_value = MockModelResponse()
    
    # Test our wrapper
    client = UniversalLLM()
    result = client.generate(model="gpt-4o", prompt="Say hello")
    
    # Verify the mock was called correctly
    mock_completion.assert_called_once()
    kwargs = mock_completion.call_args.kwargs
    assert kwargs.get("model") == "gpt-4o", "litellm.completion was not called with the right model"
    assert "messages" in kwargs, "litellm.completion must be called with a messages array"
    assert len(kwargs["messages"]) > 0, "messages array is empty"
    assert kwargs["messages"][0].get("content") == "Say hello", "User prompt not passed correctly"
    
    # Verify the strict normalization output format
    assert isinstance(result, dict), "Must return a dictionary"
    assert result.get("content") == "Hello from the LLM!", "Content not extracted correctly"
    assert result.get("model") == "gpt-4o", "Model name missing from result dictionary"
    assert "usage" in result, "Usage dictionary is missing"
    assert result["usage"]["total_tokens"] == 10, "Total tokens not properly extracted"
    assert result["usage"]["prompt_tokens"] == 5, "Prompt tokens not properly extracted"
