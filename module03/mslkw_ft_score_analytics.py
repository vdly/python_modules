import sys

def ft_score_analytics() -> None:
    print("=== PLayer Score Analytics ===")

    print()

def convert_score(str_list: list[str]) -> list[int]:
    int_list: list[int] = []

    for str in str_list:
        try:
            int_list.append(int(str))
        except ValueError:
            print("Error, Score Invalid")

    return int_list

def main(argv: list[str]) -> None:
    score_list = convert_score()

    

if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
    main(sys.argv)