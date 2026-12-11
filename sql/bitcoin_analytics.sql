
-- 1. View all daily Bitcoin summaries
SELECT *
FROM bitcoin_daily_summary
ORDER BY trading_date;

-- 2. Find the highest daily closing price
SELECT trading_date, average_close_price
FROM bitcoin_daily_summary
ORDER BY average_close_price DESC
LIMIT 1;

-- 3. Find days with trading volume above 30000
SELECT trading_date, total_volume
FROM bitcoin_daily_summary
WHERE total_volume > 30000
ORDER BY total_volume DESC;

-- 4. Calculate average closing price
SELECT AVG(average_close_price) AS overall_average_close
FROM bitcoin_daily_summary;

-- 5. Calculate total trades
SELECT SUM(total_trades) AS total_trades
FROM bitcoin_daily_summary;
