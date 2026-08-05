@echo off

echo ============================== > project_source.txt
echo PROJECT TREE >> project_source.txt
echo ============================== >> project_source.txt
tree /F >> project_source.txt

echo. >> project_source.txt

for %%D in (
config
services
workers
utils
models
pipeline
) do (
    if exist %%D (
        for /R %%D %%f in (*.py) do (
            echo. >> project_source.txt
            echo ===================================================== >> project_source.txt
            echo FILE: %%f >> project_source.txt
            echo ===================================================== >> project_source.txt
            type "%%f" >> project_source.txt
        )
    )
)

if exist main.py (
    echo. >> project_source.txt
    echo ===================================================== >> project_source.txt
    echo FILE: main.py >> project_source.txt
    echo ===================================================== >> project_source.txt
    type main.py >> project_source.txt
)

echo Done.
pause