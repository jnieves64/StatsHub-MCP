PRAGMA foreign_keys=ON;
PRAGMA synchronous=FULL;
CREATE TABLE IF NOT EXISTS deadlines(run TEXT PRIMARY KEY, end_utc REAL, last_utc REAL, settings TEXT);
CREATE TABLE IF NOT EXISTS ledger(id TEXT PRIMARY KEY, cost INTEGER, group_name TEXT, millis REAL, stamp REAL);
CREATE TABLE IF NOT EXISTS events(seq INTEGER PRIMARY KEY, stamp REAL, kind TEXT, info TEXT);
CREATE TABLE IF NOT EXISTS staged(id TEXT PRIMARY KEY, digest TEXT);
CREATE TABLE IF NOT EXISTS runs(id TEXT PRIMARY KEY, started REAL NOT NULL, policy TEXT NOT NULL, state TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS jobs(
 id TEXT PRIMARY KEY, run TEXT REFERENCES runs NOT NULL, pos INTEGER NOT NULL,
 fingerprint TEXT NOT NULL, spec TEXT NOT NULL CHECK(json_valid(spec)),
 state TEXT NOT NULL DEFAULT 'pending', source TEXT REFERENCES attempts, UNIQUE(run,pos));
CREATE TABLE IF NOT EXISTS attempts(
 id TEXT PRIMARY KEY, job TEXT REFERENCES jobs NOT NULL, seq INTEGER NOT NULL CHECK(seq>0),
 charged REAL NOT NULL, state TEXT NOT NULL, error TEXT, retry_at REAL, UNIQUE(job,seq));
CREATE TABLE IF NOT EXISTS responses(
 attempt TEXT PRIMARY KEY REFERENCES attempts, received REAL NOT NULL, status INTEGER NOT NULL,
 body BLOB NOT NULL, sha TEXT NOT NULL CHECK(length(sha)=64), model TEXT);
CREATE TABLE IF NOT EXISTS checkpoints(
 job TEXT PRIMARY KEY REFERENCES jobs, confirmed REAL NOT NULL, action TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS versions(
 entity TEXT NOT NULL, rev INTEGER NOT NULL CHECK(rev>0), value TEXT NOT NULL,
 sha TEXT NOT NULL, attempt TEXT NOT NULL REFERENCES responses, PRIMARY KEY(entity,rev));
CREATE VIEW IF NOT EXISTS current_records AS SELECT * FROM versions v WHERE rev=(
 SELECT max(rev) FROM versions WHERE entity=v.entity);
CREATE INDEX IF NOT EXISTS cache_lookup ON jobs(fingerprint,state);
CREATE INDEX IF NOT EXISTS budget ON attempts(charged);
CREATE VIEW IF NOT EXISTS consumption AS SELECT count(*) charged,
 coalesce(sum(seq>1),0) retries, count(error) errors,
 (SELECT count(*) FROM jobs WHERE state='cached') reused FROM attempts;
