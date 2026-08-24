from src.utils import build_query, clean_text, validate_query

def test_clean_text():
    assert clean_text("  hello\n world ") == "hello world"

def test_build_query():
    assert build_query("Paper title", "My title", "") == "My title"
    assert "Abstract" in build_query("Title + abstract", "Title", "Abstract")

def test_validate_query():
    assert validate_query("A short research problem") [0]
    assert not validate_query("hi")[0]
