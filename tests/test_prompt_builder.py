from lambda_functions.incident_explainer.prompt_builder import build_incident_prompt
def test_prompt_builder_contains_dataset():
    prompt = build_incident_prompt({"dataset_name":"orders","anomaly_type":"row_count_drop","actual_value":100,"expected_value":1000,"severity":"HIGH","details":{}})
    assert "orders" in prompt
