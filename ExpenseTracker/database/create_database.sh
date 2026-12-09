#!/bin/bash

cd "$(dirname "$0")" || exit 1

mysql -h localhost -P 3306 -u root -p < create_database.sql