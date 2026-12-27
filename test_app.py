from app.ingest import build_chunks

def test_ingest():
    chunks = build_chunks()
    assert {c["source"] for c in chunks} == {f"sample_{i}.pdf" for i in range(1, 7)}
    assert not any("](#section" in c["text"] for c in chunks)
    text = " ".join(c["text"] for c in chunks if c["source"] == "sample_5.pdf")
    assert "3%" in text and "1.5%" in text
