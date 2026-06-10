-- USING DATABASE 
USE BANK_MARKETING;
GO 

-- Conversion rate theo job
SELECT
    job,
    ROUND(
        100.0 * SUM(CASE WHEN y='yes' THEN 1 ELSE 0 END)
        / COUNT(*),
        2
    ) AS conversion_rate
FROM bank_marketing
GROUP BY job
ORDER BY conversion_rate DESC;

-- Conversion theo age_group 
SELECT
    age_group,
    COUNT(*) total_customer,
    SUM(CASE WHEN y ='yes' THEN 1 END) subscribed
FROM bank_marketing
GROUP BY age_group;


-- Duration impacts
SELECT
    long_call_flag,
    COUNT(*) customers,
    AVG(duration) avg_duration
FROM bank_marketing
GROUP BY long_call_flag;

-- Loan impacts 
SELECT
    loan_status,
    COUNT(*),
    SUM(CASE WHEN y ='yes' THEN 1 END)
FROM bank_marketing
GROUP BY loan_status;

-- Top-performing month
SELECT
    month,
    SUM(CASE WHEN y ='yes' THEN 1 END) success
FROM bank_marketing
GROUP BY month
ORDER BY success DESC;

