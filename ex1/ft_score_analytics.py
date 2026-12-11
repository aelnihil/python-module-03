import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    argc: int = len(sys.argv)
    scores: list[int] = []
    if argc == 1:
        print("No scores provided. Usage: python3",
              "ft_score_analytics.py <score1> <score2> ...")
