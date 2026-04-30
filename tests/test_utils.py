from api.utils import estimate_openai_cost

def test_cost_estimation_returns_float():
    cost = estimate_openai_cost("hello", "world")
    assert isinstance(cost, float)
    assert cost >= 0
