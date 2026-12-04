import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    if len(sys.argv) <= 1:
        print(
            f"No scores provided. Usage: python3 "
            f"{sys.argv[0]} <score1> <score2> ..."
        )
        return
    scores = []
    for arg in sys.argv[1:]:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Invalid parameter: '{arg}'")
    print(f"Scores processed: {scores}")
    lenght = len(scores)
    print(f"Total players: {lenght}")
    somme = sum(scores)
    print(f"Total score: {somme}")
    average: float = somme / lenght
    print(f"Average score: {average}")
    maxVal = max(scores)
    print(f"High score: {maxVal}")
    minVal = min(scores)
    print(f"Low score: {minVal}")
    rangeVal = maxVal - minVal
    print(f"Score range: {rangeVal}")


if __name__ == "__main__":
    ft_score_analytics()
