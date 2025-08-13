from engine import run_pipeline


PORTFOLIO_PATH = "data/mock_portfolio.csv"


def main():
    result = run_pipeline(PORTFOLIO_PATH)
    print(result)

if __name__ == "__main__":
    main()
