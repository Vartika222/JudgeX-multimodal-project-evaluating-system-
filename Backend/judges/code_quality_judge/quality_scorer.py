from typing import Dict


def score_code_quality(signals: Dict) -> Dict:
    scores = {}

    # Readability & Maintainability
    scores["readability"] = 5 if signals["long_files"] == 0 else max(1, 5 - signals["long_files"])

    # Modularity
    scores["modularity"] = 5 if signals["total_code_files"] >= 5 else 2

    # Error handling
    scores["error_handling"] = min(5, 1 + signals["try_except_blocks"])

    # Testing
    scores["testing"] = 5 if signals["tests_present"] else 1

    # Documentation
    scores["documentation"] = 5 if signals["docs_present"] else 2

    # Code hygiene
    scores["hygiene"] = 5 if signals["todos"] == 0 else max(1, 5 - signals["todos"])

    overall = round(sum(scores.values()) / len(scores), 2)

    return {
        "subscores": scores,
        "overall_score": overall,
    }
