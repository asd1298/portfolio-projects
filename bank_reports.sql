-- Reconcile account balances against the ledger.

SELECT a.account_id, a.balance_cents AS recorded_balance,
COALESCE(SUM(l.delta_cents),0) AS ledger_balance
FROM account a LEFT JOIN ledger l ON a.account_id=l.account_id
GROUP BY a.account_id,a.balance_cents ORDER BY a.account_id;
