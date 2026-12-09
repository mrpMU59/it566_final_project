#!/bin/bash

cd "$(dirname "$0")" || exit 1

if ! command -v mysql &> /dev/null; then
    echo "The mysql client was not found."
    exit 1
fi

echo "Running drop_database.sql..."
mysql $MYSQL_OPTS < sql/drop_database.sql || { echo "FAILED"; exit 1; }

echo "Database dropped."