# Final Project for Testing and DevOps (CS 333)
Programmer: Ernest Velasquez <br>
Application Tested: Video Game Sales CLI <br>
A Python CLI application which queries video game sales data using PostgreSQL. 

## Running the Application
Docker Desktop is needed. After cloning the repository, simply have Docker Desktop running and double-click run_app.bat. This will automatically build the Docker image, initialize the PostgreSQL database, load in the data, and launch the CLI. 

## CI
GitHub Actions automatically runs tests and builds and packages the Docker image whenever a change is pushed.
