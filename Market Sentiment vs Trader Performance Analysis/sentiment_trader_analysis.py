import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# LOAD DATA
# -----------------------------
trader = pd.read_csv("c:/Users/kabish saxena/Downloads/historical_data.csv")
sentiment = pd.read_csv("c:/Users/kabish saxena/Downloads/fear_greed_index.csv")

# -----------------------------
# CLEAN COLUMN NAMES
# -----------------------------
trader.columns = trader.columns.str.strip().str.lower()
sentiment.columns = sentiment.columns.str.strip().str.lower()

print("Trader columns:", trader.columns)
print("Sentiment columns:", sentiment.columns)

# -----------------------------
# FIX DATE FORMAT (IMPORTANT)
# -----------------------------
trader['timestamp ist'] = pd.to_datetime(
    trader['timestamp ist'],
    dayfirst=True,
    errors='coerce'
)

trader['date'] = trader['timestamp ist'].dt.date

sentiment['date'] = pd.to_datetime(
    sentiment['date'],
    dayfirst=True,
    errors='coerce'
).dt.date

# -----------------------------
# MERGE DATA
# -----------------------------
data = pd.merge(trader, sentiment, on='date')

# Rename column
data.rename(columns={'classification': 'sentiment'}, inplace=True)

# -----------------------------
# USE CORRECT PNL COLUMN
# -----------------------------
pnl = 'closed pnl'

# Create profit column
data['profit'] = data[pnl].apply(lambda x: 1 if x > 0 else 0)

# -----------------------------
# ANALYSIS
# -----------------------------
print("\n===== ANALYSIS =====")

# Average PnL
avg_pnl = data.groupby('sentiment')[pnl].mean()
print("\nAverage PnL:\n", avg_pnl)

# Win Rate
win_rate = data.groupby('sentiment')['profit'].mean()
print("\nWin Rate:\n", win_rate)

# Trade Count
trade_count = data['sentiment'].value_counts()
print("\nTrade Count:\n", trade_count)

# -----------------------------
# GRAPHS
# -----------------------------

# Avg PnL graph
avg_pnl.plot(kind='bar')
plt.title("Average PnL by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("PnL")
plt.show()

# Win Rate graph
win_rate.plot(kind='bar')
plt.title("Win Rate by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Win Rate")
plt.show()

# Trade Count graph
trade_count.plot(kind='bar')
plt.title("Trade Count by Sentiment")
plt.xlabel("Sentiment")
plt.ylabel("Number of Trades")
plt.show()