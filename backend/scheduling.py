def next_interval(current_days: int, rating: str) -> int:
    base = max(current_days, 1)
    if rating == "again":
        return 1
    if rating == "hard":
        return base
    if rating == "good":
        return base * 2
    if rating == "easy":
        return base * 3
    raise ValueError(f"Unknown rating: {rating}")