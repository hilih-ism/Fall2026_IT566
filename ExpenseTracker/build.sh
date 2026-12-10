#!/bin/bash

cd "$(dirname "$0")" || exit 1

if ! command -v pipenv > /dev/null; then
    echo "Pipenv is not installed."
    exit 1
fi

case "$1" in
    install)
        pipenv install
        ;;
    run)
        pipenv run python src/main.py --config config/database.yaml
        ;;
    create-db)
        bash database/create_database.sh
        ;;
    drop-db)
        bash database/drop_database.sh
        ;;
    *)
        echo "Usage: bash build.sh {install|run|create-db|drop-db}"
        ;;
esac