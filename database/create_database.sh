#!/bin/bash

cd "$(dirname "$0")" || exit 1

if ! command -v mysql &> /dev/null; then
    echo "The mysql client was not found."
    exit 1
fi

run_sql() {
    echo "Running $1..."
    mysql $MYSQL_OPTS < "sql/$1" || { echo "FAILED: $1"; exit 1; }
}

run_sql create_database.sql
echo "Database created."

run_sql create_tables.sql
echo "Table created."