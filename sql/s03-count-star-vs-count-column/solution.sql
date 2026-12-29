-- Per gym: all visits, visits made by members, and how many different members came.
SELECT
    gym,
    COUNT(*) AS visits,                             -- every row
    COUNT(member_id) AS member_visits,              -- rows where member_id is not NULL
    COUNT(DISTINCT member_id) AS different_members  -- different values, NULL left out
FROM visits
GROUP BY gym
ORDER BY gym;
