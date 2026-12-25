def calculate_rice(reach, impact, confidence, effort):

    if effort <= 0:
        raise ValueError("Effort must be greater than zero.")

    if reach < 0:
        raise ValueError("Reach cannot be negative.")

    if not 0 <= confidence <= 100:
        raise ValueError("Confidence must be between 0 and 100.")

    rice_score = (
        reach * impact * (confidence / 100)
    ) / effort

    return round(rice_score, 2)

def calculate_rice(reach, impact, confidence, effort):

    if effort <= 0:
        raise ValueError("Effort must be greater than zero.")

    if reach < 0:
        raise ValueError("Reach cannot be negative.")

    if impact < 0:
        raise ValueError("Impact cannot be negative.")

    if not 0 <= confidence <= 100:
        raise ValueError("Confidence must be between 0 and 100.")

    rice_score = (
        reach * impact * (confidence / 100)
    ) / effort

    return round(rice_score, 2)


def rank_backlog_items(items):

    return sorted(
        items,
        key=lambda item: item["rice_score"],
        reverse=True
    )

def rank_backlog_items(items):

    return sorted(
        items,
        key=lambda item: item["rice_score"],
        reverse=True
    )