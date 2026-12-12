import sys


def ft_score_analytics() -> None:
    print("=== Player Score Analytics ===")
    scores = []
    # scores: list[int] = []
    for args in sys.argv[1:]:
        try:
            scores.append(int(args))
        except ValueError:
            print(f"Invalid parameter: '{args}'")

    if len(scores) == 0:
        print("No scores provided. Usage: python3 \
ft_score_analytics.py <score1> <score2> ...")
        return

    print("Scores processed:", scores)
    print("Total players:", len(scores))
    print("Total score:", sum(scores))
    print(f"Average score: {(sum(scores) / len(scores)):.1f}")
    print("High score:", max(scores))
    print("Low score:", min(scores))
    print("Score range:", (max(scores) - min(scores)))


if __name__ == "__main__":
    ft_score_analytics()
