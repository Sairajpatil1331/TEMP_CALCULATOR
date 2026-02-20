Project: Global Real-Time Weather Monitor & Data Processor

1. Theoretical Concepts Applied

Variables & Data Types: Utilized strings for user input, floats for temperature/wind data, and complex nested dictionaries and lists to parse JSON payloads from external APIs.

Operators: Implemented comparison operators (>, <) to evaluate weather conditions against baseline thresholds.

Input/Output (I/O): Used input() to capture dynamic locations from the client and print() with formatted f-strings (f"{var}") to generate a clean, readable UI in the console.

Conditional Statements: Engineered if-elif-else logic blocks to classify temperature data into readable statuses (e.g., "Hot", "Cold", "Moderate") and handle missing API data gracefully.

Loops: * Deployed a while True loop to continuously gather user input until a break condition ('done') was met.

Applied a for loop to iterate through the dynamically generated list of cities and process their respective data points sequentially.

2. Hands-On & Client Project Execution
Instead of building a basic static calculator, I engineered a Dynamic Data Processing Script that handles real-time data flow.

Geocoding Integration: The script translates user-inputted city names into exact latitude and longitude coordinates via the Open-Meteo Geocoding API.

Real-Time Processing: It automatically fetches live weather data (temperature, wind speed) for those coordinates, evaluates the metrics, and outputs a formatted status report for the client.

Error Handling: Implemented try-except blocks to prevent system crashes during network requests or invalid user inputs.

3. Version Control (Bonus)

Managed the project workflow using Git, successfully adding, committing, and pushing the codebase to a remote GitHub repository to simulate a professional engineering environment.
