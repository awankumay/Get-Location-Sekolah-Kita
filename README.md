# School Data Extraction Project

This project is designed to extract school data from the Indonesian Ministry of Education and Culture's website using web scraping techniques. The extracted data includes information about schools such as their names, addresses, and geographical coordinates.

## Project Structure

```
school-data-extraction
├── scripts
│   └── setup_and_run.sh    # Shell script to set up the environment and run the extraction script
├── src
│   └── get_maps.py         # Python script for extracting school data
├── requirements.txt         # List of required Python packages
├── .gitignore               # Files and directories to be ignored by Git
└── README.md                # Project documentation
```

## Requirements

Before running the project, ensure you have Python 3 installed on your machine. This project requires the following Python packages:

- requests
- beautifulsoup4
- pandas (optional, for Excel export)
- openpyxl (optional, for Excel export)
- lxml

## Setup Instructions

1. **Clone the repository** (if applicable):
   ```bash
   git clone <repository-url>
   cd school-data-extraction
   ```

2. **Run the setup script**:
   ```bash
   cd scripts
   ./setup_and_run.sh
   ```

This script will create a virtual environment, install the required packages, and execute the data extraction script.

## Usage

After running the setup script, the `get_maps.py` script will automatically execute and extract the school data based on the specified parameters in the script. The extracted data will be saved in a CSV file format.

## Contributing

Contributions to this project are welcome. Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.