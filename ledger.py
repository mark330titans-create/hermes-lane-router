#!/usr/bin/env python3
"""Ledger: a tiny SQLite log for a chief-of-staff agent.

Every request gets one row: what was asked, which lane handled it, its status,
and a one-line result. Nothing is deleted, so "what was that idea about X?" is
a search, not a memory test.

Usage:
  python3 ledger.py add "Original request, in the user's own words" --lane research
  python3 ledger.py update 3 --status answered --result "One-line outcome"
  python3 ledger.py list --open
  python3 ledger.py list --stale-days 7      # waiting-on-user items going cold
  python3 ledger.py search "keyword"

The database path comes from LEDGER_DB (default: ./ledger.db).
"""
import argparse
import os
import sqlite3

DB = os.environ.get("LEDGER_DB", "ledger.db")
STATUSES = ("open", "answered", "waiting-on-user", "parked", "done")

SCHEMA = """
create table if not exists ledger(
  id integer primary key autoincrement,
  created text default (datetime('now','localtime')),
  updated text,
  original text not null,
  lane text not null,
  status text not null default 'open',
  result text default '',
  session_id text default ''
)"""


def connect():
    c = sqlite3.connect(DB)
    c.row_factory = sqlite3.Row
    c.execute(SCHEMA)
    return c


def show(rows):
    for r in rows:
        print(f"#{r['id']} {r['created'][:16]} [{r['lane']}/{r['status']}] {r['original'][:110]}")
        if r["result"]:
            print(f"     -> {r['result'][:140]}")
    if not rows:
        print("(none)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("add")
    a.add_argument("original")
    a.add_argument("--lane", required=True)
    a.add_argument("--status", default="open", choices=STATUSES)
    a.add_argument("--result", default="")
    a.add_argument("--session", default="")
    u = sp.add_parser("update")
    u.add_argument("id", type=int)
    u.add_argument("--status", choices=STATUSES)
    u.add_argument("--result")
    u.add_argument("--session")
    u.add_argument("--lane")
    l = sp.add_parser("list")
    l.add_argument("--status")
    l.add_argument("--lane")
    l.add_argument("--open", action="store_true", help="open, waiting-on-user, or parked")
    l.add_argument("--stale-days", type=int, help="waiting-on-user older than N days")
    s = sp.add_parser("search")
    s.add_argument("term")
    x = ap.parse_args()
    c = connect()

    if x.cmd == "add":
        cur = c.execute(
            "insert into ledger(original,lane,status,result,session_id,updated) "
            "values(?,?,?,?,?,datetime('now','localtime'))",
            (x.original, x.lane, x.status, x.result, x.session),
        )
        c.commit()
        print("logged #", cur.lastrowid)
    elif x.cmd == "update":
        fields = {k: v for k, v in dict(status=x.status, result=x.result,
                                        session_id=x.session, lane=x.lane).items() if v is not None}
        if not fields:
            ap.error("nothing to update")
        c.execute(
            f"update ledger set {','.join(k + '=?' for k in fields)},"
            "updated=datetime('now','localtime') where id=?",
            [*fields.values(), x.id],
        )
        c.commit()
        print("updated #", x.id)
    elif x.cmd == "list":
        q, p = "select * from ledger where 1=1", []
        if x.status:
            q += " and status=?"; p.append(x.status)
        if x.lane:
            q += " and lane=?"; p.append(x.lane)
        if x.open:
            q += " and status in ('open','waiting-on-user','parked')"
        if x.stale_days:
            q += (" and status='waiting-on-user' and julianday('now','localtime')"
                  "-julianday(coalesce(updated,created))>?")
            p.append(x.stale_days)
        show(c.execute(q + " order by id desc limit 50", p).fetchall())
    else:
        t = f"%{x.term}%"
        show(c.execute("select * from ledger where original like ? or result like ? "
                       "order by id desc limit 30", (t, t)).fetchall())


if __name__ == "__main__":
    main()
