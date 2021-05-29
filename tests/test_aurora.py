from src.aurora import (
    infer_column_type,
    identify_oddballs,
    render_value_histogram,
    summarize_columns,
)


def test_infer_column_type_numbers():
    assert infer_column_type(["1", "2", "3"]) == "int"
    assert infer_column_type(["1.5", "2.6"]) == "float"
    assert infer_column_type(["abc", "123a"]) == "text"


def test_identify_oddballs_filters_rare_values():
    values = ["a", "a", "b", "c", "x", "y", "x"]
    oddballs = identify_oddballs(values)
    assert "y" in oddballs


def test_summarize_columns_maintains_samples():
    rows = [
        {"foo": "1", "bar": "x"},
        {"foo": "2", "bar": "x"},
        {"foo": "3", "bar": "y"},
    ]
    summaries = summarize_columns(rows, limit=2)
    assert any(s.name == "foo" and len(s.sample_values) == 2 for s in summaries)


def test_histogram_shows_value_length():
    histogram = render_value_histogram([("a", 3), ("b", 1)])
    assert "a:" in histogram and "b:" in histogram
