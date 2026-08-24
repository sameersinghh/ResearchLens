from src.recommender import recommend

def test_recommend_returns_ranked_results():
    papers = [
        {"_id":"1","title":"Transformer attention","abstract":"attention sequence modeling","year":"2018","authors":[]},
        {"_id":"2","title":"Plant biology","abstract":"photosynthesis plants","year":"2018","authors":[]},
    ]
    results = recommend("transformer attention sequence", papers, top_k=2, min_score=0)
    assert results[0]["paper"]["_id"] == "1"
