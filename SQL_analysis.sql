create database navi_fraud_analysis;

USE navi_fraud_analysis;

-- 1. TOTAL TRANSACTIONS
SELECT COUNT(*) AS Total_Transactions
FROM navi_fraud_data;

-- 2. FRAUD VS GENUINE TRANSACTIONS
SELECT
    isFraud,
    COUNT(*) AS Transaction_Count
FROM navi_fraud_data
GROUP BY isFraud;

-- 3. FRAUD PERCENTAGE
SELECT
    isFraud,
    COUNT(*) AS Transaction_Count,
    ROUND(
        COUNT(*) * 100.0 /
        (SELECT COUNT(*) FROM navi_fraud_data),
        4
    ) AS Percentage
FROM navi_fraud_data
GROUP BY isFraud;

-- 4. TRANSACTION TYPE DISTRIBUTION
SELECT
    type,
    COUNT(*) AS Total_Transactions
FROM navi_fraud_data
GROUP BY type
ORDER BY Total_Transactions DESC;

-- 5. FRAUD TRANSACTIONS BY TYPE
SELECT
    type,
    COUNT(*) AS Fraud_Transactions
FROM navi_fraud_data
WHERE isFraud = 1
GROUP BY type
ORDER BY Fraud_Transactions DESC;

-- 6. FRAUD RATE BY TRANSACTION TYPE
SELECT
    type,
    COUNT(*) AS Total_Transactions,
    SUM(isFraud) AS Fraud_Transactions,
    ROUND(AVG(isFraud) * 100, 4) AS Fraud_Rate_Percentage
FROM navi_fraud_data
GROUP BY type
ORDER BY Fraud_Rate_Percentage DESC;

-- 7. TOTAL TRANSACTION AMOUNT BY TYPE
SELECT
    type,
    SUM(amount) AS Total_Amount,
    ROUND(AVG(amount), 2) AS Average_Amount
FROM navi_fraud_data
GROUP BY type
ORDER BY Total_Amount DESC;

-- 8. TOTAL FRAUD AMOUNT
SELECT
    SUM(amount) AS Total_Fraud_Amount
FROM navi_fraud_data
WHERE isFraud = 1;

-- 9. AVERAGE FRAUD TRANSACTION AMOUNT
SELECT
    AVG(amount) AS Average_Fraud_Amount
FROM navi_fraud_data
WHERE isFraud = 1;

-- 10. HIGHEST FRAUD TRANSACTION
SELECT
    *
FROM navi_fraud_data
WHERE isFraud = 1
ORDER BY amount DESC
LIMIT 10;

-- 11. FRAUD TRANSACTIONS BY TIME STEP
SELECT
    step,
    COUNT(*) AS Fraud_Transactions
FROM navi_fraud_data
WHERE isFraud = 1
GROUP BY step
ORDER BY step;

-- 12. FRAUD RATE BY TIME STEP
SELECT
    step,
    COUNT(*) AS Total_Transactions,
    SUM(isFraud) AS Fraud_Transactions,
    ROUND(AVG(isFraud) * 100, 4) AS Fraud_Rate
FROM navi_fraud_data
GROUP BY step
ORDER BY Fraud_Rate DESC;

-- 13. TOP 10 SENDER ACCOUNTS BY FRAUD COUNT
SELECT
    nameOrig,
    COUNT(*) AS Fraud_Count,
    SUM(amount) AS Total_Fraud_Amount
FROM navi_fraud_data
WHERE isFraud = 1
GROUP BY nameOrig
ORDER BY Fraud_Count DESC
LIMIT 10;

-- 14. TOP 10 RECEIVER ACCOUNTS BY FRAUD COUNT
SELECT
    nameDest,
    COUNT(*) AS Fraud_Count,
    SUM(amount) AS Total_Fraud_Amount
FROM navi_fraud_data
WHERE isFraud = 1
GROUP BY nameDest
ORDER BY Fraud_Count DESC
LIMIT 10;

-- 15. FRAUD BY FLAGGED STATUS
SELECT
    isFlaggedFraud,
    COUNT(*) AS Total_Transactions,
    SUM(isFraud) AS Actual_Fraud
FROM navi_fraud_data
GROUP BY isFlaggedFraud;

-- 16. FRAUD TRANSACTIONS WITH ZERO NEW ORIGIN BALANCE
SELECT
    COUNT(*) AS Fraud_With_Zero_Origin_Balance
FROM navi_fraud_data
WHERE isFraud = 1
AND newbalanceOrig = 0;

-- 17. FRAUD TRANSACTIONS WITH ZERO DESTINATION BALANCE
SELECT
    COUNT(*) AS Fraud_With_Zero_Destination_Balance
FROM navi_fraud_data
WHERE isFraud = 1
AND newbalanceDest = 0;

-- 18. FRAUD AMOUNT BY TRANSACTION TYPE
SELECT
    type,
    SUM(amount) AS Total_Fraud_Amount,
    AVG(amount) AS Average_Fraud_Amount
FROM navi_fraud_data
WHERE isFraud = 1
GROUP BY type
ORDER BY Total_Fraud_Amount DESC;

-- 19. FRAUD TRANSACTION AMOUNT DISTRIBUTION
SELECT
    CASE
        WHEN amount < 10000 THEN 'Below 10K'
        WHEN amount < 50000 THEN '10K - 50K'
        WHEN amount < 100000 THEN '50K - 1L'
        WHEN amount < 500000 THEN '1L - 5L'
        ELSE 'Above 5L'
    END AS Amount_Range,
    COUNT(*) AS Fraud_Transactions,
    SUM(amount) AS Total_Fraud_Amount
FROM navi_fraud_data
WHERE isFraud = 1
GROUP BY Amount_Range
ORDER BY Fraud_Transactions DESC;

-- 20. FRAUD VS GENUINE AMOUNT COMPARISON
SELECT
    isFraud,
    COUNT(*) AS Transaction_Count,
    SUM(amount) AS Total_Amount,
    AVG(amount) AS Average_Amount
FROM navi_fraud_data
GROUP BY isFraud;

