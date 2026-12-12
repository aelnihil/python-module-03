import sys

if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    argc: int = len(sys.argv)
    scores: list[int] = []
    if argc == 1:
        print("No scores provided. Usage: python3",
              "ft_score_analytics.py <score1> <score2> ...")
    else:
        for arg in sys.argv[1:]:
            try:
                scores += [int(arg)]
            except ValueError:
                print(f"Invalid parameter: '{arg}'")
        if (len(scores)):
            print(f"Scores processed: {scores}")
            print(f"Total players: {len(scores)}")
            print(f"Total score: {sum(scores)}")
            print(f"Average score: {sum(scores) / len(scores)}")
            print(f"High score: {max(scores)}")
            print(f"Low score: {min(scores)}")
            print(f"Score range: {max(scores) - min(scores)}")
        else:
            print("No scores provided. Usage: "
                  "python3 ft_score_analytics.py <score1> <score2> ...")
