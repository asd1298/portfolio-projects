
CREATE TABLE customer (customer_id TEXT PRIMARY KEY, label TEXT NOT NULL);
CREATE TABLE account (
  account_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL REFERENCES customer(customer_id),
  balance_cents INTEGER NOT NULL CHECK(balance_cents>=0));
CREATE TABLE ledger (
  ledger_id INTEGER PRIMARY KEY, account_id TEXT NOT NULL REFERENCES account(account_id),
  transaction_id TEXT NOT NULL, delta_cents INTEGER NOT NULL CHECK(delta_cents<>0),
  kind TEXT NOT NULL CHECK(kind IN ('deposit','transfer','withdrawal')));
CREATE INDEX ledger_account_idx ON ledger(account_id);
