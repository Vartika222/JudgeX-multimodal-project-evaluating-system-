class DisagreementDetector:
    @staticmethod
    def analyze(outputs):
        scores = []
        for v in outputs.values():
            if isinstance(v, dict) and "score" in v:
                scores.append(v["score"])
        
        if len(scores) < 2:
            return {"disagreement": False, "variance": 0}
        
        mean_score = sum(scores) / len(scores)
        variance = sum((s - mean_score) ** 2 for s in scores) / len(scores)
        
        return {
            "disagreement": variance > 1.0,
            "variance": round(variance, 2),
            "score_range": [min(scores), max(scores)]
        }