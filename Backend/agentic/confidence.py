class ConfidenceCalibrator:
    @staticmethod
    def calibrate(outputs):
        confidences = [
            v.get("confidence", 0.7)
            for v in outputs.values()
            if isinstance(v, dict)
        ]
        
        if not confidences:
            return {"average_confidence": 0.3, "confidence_penalty": 0.5}
        
        avg_conf = sum(confidences) / len(confidences)
        penalty = max(0, 0.8 - avg_conf)
        
        return {
            "average_confidence": round(avg_conf, 2),
            "confidence_penalty": round(penalty, 2)
        }