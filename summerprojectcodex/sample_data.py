SAMPLE_CSV_CONTENT = """ticker,quantity,price
AAPL,10,150
MSFT,5,250
GOOGL,3,100
"""

def write_sample_csv(path):
    with open(path, 'w') as f:
        f.write(SAMPLE_CSV_CONTENT)
    return path
