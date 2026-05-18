def average_score(scores):
    if not scores:
        return 0
    return sum(scores) / len(scores)


def classify_score(score):
    if score >= 90:
        return "excellent"
    if score >= 70:
        return "good"
    if score >= 50:
        return "needs_review"
    return "restart"


def summarize_scores(scores):
    avg = average_score(scores)
    label = classify_score(avg)
    return {
        "count": len(scores),
        "average": avg,
        "label": label,
    }


study_scores = [60, 75, 80, 90]
summary = summarize_scores(study_scores)

print(summary)
