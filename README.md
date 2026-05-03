\# ZecurX Cross-Platform AI Enumeration Tool



A Python-based command-line interface (CLI) built for system enumeration and automated vulnerability analysis. This tool gathers live operating system, network, and process data, and utilizes the Google Gemini AI to generate a professional cybersecurity risk report.



\*\*Author:\*\* AdhinkrishnaUS



\## Features

\* \*\*OS Enumeration:\*\* Extracts hardware details, OS version, CPU, and RAM metrics.

\* \*\*Network Scanning:\*\* Identifies hostnames, local IP addresses, and active network adapters.

\* \*\*Process Monitoring:\*\* Pinpoints the top 5 memory-consuming processes currently active on the system.

\* \*\*AI Vulnerability Analysis:\*\* Integrates with the Gemini 2.5 Flash model to act as a Senior Security Analyst, reviewing the system footprint and calculating a Security Risk Score.



\## Prerequisites

\* Python 3.x

\* A valid Google Gemini API Key



\## Installation



1\. Clone this repository to your local machine.

2\. Install the required Python dependencies:

&#x20;  ```bash

&#x20;  pip install typer psutil rich python-dotenv google-genai

