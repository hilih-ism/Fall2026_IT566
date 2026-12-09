#!/bin/bash

cd "$(dirname "$0")" || exit 1

read -r -p "Delete the expense database? (yes/no): " confirmation

if [[ "$confirmation" == "yes" ]]; then
    mysql -h localhost -P 3306 -u root -p < drop_database.sql
else
    echo "Operation cancelled."
fi