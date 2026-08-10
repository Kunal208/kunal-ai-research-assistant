# kunal-ai-research-assistant
Week 1
Goal Summary: focused on setting up the AI Research Assistant project and planning how it will be developed. The main goal was to create a clear set of project requirements and become familiar with GitHub.

Deliverables Completed: Completed the file structure of the python virtual enviornment and created a requierments doccument

Technical Implementation: how you built it: I used Git and GitHub Desktop to organize and document the project.

Learnings: I learned how Github desktop tracks changes to a project through commits and branches, making it easier to collaborate and manage versions 

Challenges & Resolutions: None this week 

Timeline & Execution: I planned to complete the project setup, write the requirements document, and practice the GitHub workflow and I completed all of these tasks as planned 

Quality & Testing:I reveiwed the requierments of the project to determine what was and wasent neccesairy

Collaboration & Feedback: I changes the wat I take notes and added this to the readme

Week 2
Goal Summary:This week was focused on learning how APIs work and building the first backend service for the AI Research Assistant. I created endpoints that can receive requests and return responses, which will serve as the foundation for future AI functionality.

 Deliverables Completed:I built a FastAPI backend with /health and /ask endpoints and created docs/api.md to document how each endpoint works.

Technical Implementation:I used Python, FastAPI, Uvicorn, and Pydantic to create the backend, define API routes, validate incoming requests, and test the service locally.

Learnings:I learned how APIs allow different parts of an application to communicate through requests and responses, and I learned how HTTP methods like GET and POST are used for different types of interactions.

Challenges & Resolutions:I ran into issues activating the virtual environment and running FastAPI because of Python path and folder naming problems, but I solved them by fixing the environment setup and organizing the project structure correctly.

Timeline & Execution:I planned to build the backend, test the endpoints, and document the API, and I completed all of those tasks with minor delays caused by setup and debugging issues.

Quality & Testing:I tested the /health and /ask endpoints using Postman by sending successful requests and checking that invalid inputs returned the correct error responses.

Collaboration & Feedback:reveiw jango and reasearch why each method had a different URL

Week 3
Goal Summary: This week focused on learning how data is stored, processed, and retrieved. I added a SQLite database and processed documents into chunks for future searching.

Deliverables Completed: I created a qa_log database, updated /ask to save data, added /history, and created a PDF chunking script.

Technical Implementation: I used Python, SQLite, pypdf, and JSON to store Q&A data and process documents into roughly 200-word chunks.

Learnings: I learned about the data lifecycle, relational databases, document storage, and why documents are split into smaller chunks.

Challenges & Resolutions: I had issues with Python imports, installing pypdf, and the virtual environment. I fixed them by correcting imports and using the correct Python environment.

Timeline & Execution: I built the database, /history, collected documents, and created the chunking script as planned.

Quality & Testing: I tested /ask and /history in Postman and confirmed that my documents were successfully converted into 421 chunks.

Collaboration & Feedback: