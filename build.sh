#!/bin/bash


show_help() {
    echo
    echo " Usage: ./build.sh [option]"
    echo
    echo "   --checktools   Check that the tools you need are installed"
    echo "   --install      Install the packages (pipenv install --dev)"
    echo "   --runmain      Run the application"
    echo "   --createdb     Create the database"
    echo "   --dropdb       Delete the database"
    echo "   --resetdb      Delete, then create, the database"
    echo "   --help         Show this message"
    echo
}


check_tools() {
    echo "Checking for required tools..."
    for tool in git python3 pipenv mysql
    do
        if command -v $tool &> /dev/null; then
            echo "$tool: OK"
        else
            echo "$tool: MISSING"
        fi
    done
}


run_main() {
    # Git Bash on Windows uses "python"; macOS and Linux use "python3".
    if [[ "$OSTYPE" == "msys"* ]]; then
        pipenv run python src/main.py
    else
        pipenv run python3 src/main.py
    fi
}


# $1 is the first word typed after ./build.sh, $2 is the second.
case $1 in
    --checktools)  check_tools ;;
    --install)     pipenv install --dev ;;
    --runmain)     run_main ;;
    --createdb)    ./database/create_database.sh "$2" ;;
    --dropdb)      ./database/drop_database.sh ;;
    --resetdb)     ./database/drop_database.sh && ./database/create_database.sh "$2" ;;
    --help)        show_help ;;
    *)             check_tools; show_help ;;
esac