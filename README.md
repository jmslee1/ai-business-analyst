# Company Research Agent

## Overview
The Company Research Agent is a Python application designed to assist users in researching companies. It utilizes various tools to gather business news, retrieve company details, and save the research results to a file. The agent is powered by a language model that processes user queries and provides formatted outputs.

## Project Structure
```
aiagent/
├── src/
│   └── main.py                # Main logic for the company research agent
├── tools/
│   ├── __init__.py            # Marks the tools directory as a Python package
│   ├── search_tool.py          # Implements the search tool for web searches
│   ├── company_info_tool.py    # Retrieves detailed information about companies
│   └── save_tool.py            # Handles saving research results to a file
├── .env.example                # Template for environment variables
├── requirements.txt            # Lists Python dependencies
└── README.md                   # Documentation for the project
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd aiagent
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables by copying `.env.example` to `.env` and updating the values as necessary.

## Usage
To run the Company Research Agent, execute the following command:
```
python src/main.py
```
Follow the prompts to enter the name of the company you wish to research. The agent will utilize the available tools to gather information and provide a summary.

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.