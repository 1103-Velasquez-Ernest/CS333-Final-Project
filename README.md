# Final Project for Testing and DevOps (CS 333)
Programmer: Ernest Velasquez <br>
Application Tested: Video Game Sales CLI <br>
A Python CLI application which queries video game sales data using PostgreSQL. 

## Running the Application
Docker Desktop is needed and should be running for this to work. After tests pass, the deployment package executable should be available within the GitHub Actions workflow. This can be downloaded and extracted to another folder, where running the run_app.bat will automatically load the Docker image, initialize the PostgreSQL database, load in the data, and launch the CLI.

## CI
GitHub Actions automatically runs tests and builds and packages the Docker image whenever a change is pushed.
