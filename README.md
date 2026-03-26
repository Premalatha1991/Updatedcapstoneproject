# Leave Management Agentic RAG System

## Overview

This project implements an intelligent AI Agent capable of managing employee leave queries using a combination of Retrieval-Augmented Generation (RAG), Tool Execution, and Self-Reflection.



\## Project Objective

The goal of this system is to provide a seamless interface for employees to:





Query Policies: Retrieve specific information from company leave policy PDFs using RAG.





Check Balances: Programmatically retrieve real-time leave balances via defined tools.





Apply for Leave: Execute leave applications directly through the agent interface.





Reasoning \& Reflection: The agent logs its "Thought" process and "Reflects" on the accuracy of its actions to ensure reliability.



\## Agent Architecture

The system operates on a logic-gate architecture defined in agent.py:





Intent Understanding: Analyzes the user query to determine the required action.





Tool Selection: \* Leave Tools: Logic to trigger check\_leave\_balance or apply\_leave functions.





RAG Pipeline: For general policy questions, it triggers a search through a FAISS vector store generated from leave\_policy.pdf.





Reflection Layer: Evaluates the result to confirm if the task was handled correctly.



\## Setup Steps

1\. Install Dependencies

Ensure you have Python installed, then run the following command to install required libraries like langchain, openai, faiss-cpu, and pypdf:



Bash

pip install -r requirements.txt

2\. Environment Configuration

Create a .env file in the root directory and add your API key:



Bash

OPENAI\_API\_KEY=your\_api\_key\_here

3\. Data Preparation

Place your company's leave policy document in the following directory:

data/leave\_policy.pdf



\## How to Run

Start the Agent

To interact with the agent in real-time, run the main application:



Bash

python app.py

Example Queries:



"What is my leave balance?"



"Apply leave for 2 days"



"What is the policy for sick leave?"



\## Evaluation

The system includes a dedicated evaluation script to test the agent's accuracy against predefined test cases.



To run the evaluation:



Bash

python evaluator.py

This script checks if the agent's output matches expected keywords like "Leave balance" or "Leave approved" and provides an accuracy percentage.



\## Future Improvements

Dynamic Metadata: Improve the RAG pipeline to handle multiple policy documents simultaneously.



User Authentication: Update the agent to dynamically identify the employee instead of using hardcoded IDs.



Advanced UI: Transition from the command-line interface to a web-based dashboard using Streamlit.

