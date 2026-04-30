def estimate_openai_cost(input_text: str, output_text: str) -> float:
    input_tokens = len(input_text) / 4
    output_tokens = len(output_text) / 4
    input_cost_per_1m = 0.15
    output_cost_per_1m = 0.60
    cost = (input_tokens / 1_000_000 * input_cost_per_1m) + (output_tokens / 1_000_000 * output_cost_per_1m)
    return round(cost, 6)
