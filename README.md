# Netflix Usage Analyzer

A comprehensive Streamlit web application for analyzing your Netflix viewing history. Upload your Netflix data export and get detailed insights into your viewing patterns, favorite shows, and watch time statistics.

## 🌐 Try It Online

**Live Demo**: [https://netflix-usage-analyzer.streamlit.app/](https://netflix-usage-analyzer.streamlit.app/)

No installation required! You can use the Netflix Usage Analyzer directly in your browser. Simply visit the link above and upload your Netflix viewing history CSV file to get started immediately.

## Features

- 📊 **Interactive Dashboard**: Beautiful charts and visualizations
- 🎯 **Profile-based Analysis**: Separate statistics for each Netflix profile
- 📅 **Date Range Filtering**: Analyze specific time periods
- 🥧 **Pie Charts**: Visual breakdown of watch time by series/content
- 📈 **Bar Charts**: Compare viewing time across profiles
- 🌐 **Japanese Character Support**: Properly displays international content titles
- 🎛️ **Customizable Filters**: Exclude specific content and set minimum hours thresholds

## Screenshots

The app provides:
- Watch time summary by profile
- Interactive pie charts showing content breakdown
- Detailed tables with viewing statistics
- Date range filtering capabilities

## Prerequisites

- Python 3.12 or higher
- Netflix account with data export

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/maxmazzeschi/Netflix-usage-analyzer.git
   cd Netflix-usage-analyzer
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Japanese fonts** (for international content support):
   ```bash
   bash install_japanese_font.sh
   ```

## Getting Your Netflix Data

1. Go to [Netflix Account Settings](https://www.netflix.com/account)
2. Scroll down to "Privacy" section
3. Click "Download your personal information"
4. Request your data (this may take a few days)
5. Once ready, download and extract the ZIP file
6. Look for the file named `ViewingActivity.csv`

## Usage

1. **Start the application**:
   ```bash
   streamlit run netflix-web-analyzer.py
   ```

2. **Open in browser**: The app will automatically open at `http://localhost:8501`

3. **Upload your data**: Click "Upload your Netflix viewing history CSV" and select your `ViewingActivity.csv` file

4. **Explore your data**:
   - Use the sidebar to filter by date range
   - Set minimum hours threshold for pie chart slices
   - Exclude specific shows/series from analysis per profile
   - View detailed statistics and charts

## App Interface

### Main Features

- **Summary Section**: Overview of date range, profiles, devices, and total watch time
- **Profile Comparison**: Bar chart comparing watch time across different profiles
- **Content Breakdown**: Individual pie charts for each profile showing series/content distribution
- **Detailed Tables**: Tabular view of watch time per series with sorting options

### Sidebar Controls

- **Date Range**: Filter data by start and end dates
- **Minimum Hours**: Set threshold for pie chart granularity (content below threshold grouped as "Other")
- **Profile Exclusions**: Exclude specific shows or series from analysis per profile

## Data Processing

The app processes your Netflix data by:

1. **Duration Parsing**: Converts time strings (HH:MM:SS) to seconds
2. **Series Extraction**: Groups episodes by series (content before ":" in title)
3. **Date Filtering**: Applies user-selected date ranges
4. **Profile Separation**: Analyzes each Netflix profile independently
5. **Content Aggregation**: Sums viewing time by series/content

## Technical Details

### Dependencies

- **Streamlit**: Web application framework
- **Pandas**: Data manipulation and analysis
- **Matplotlib**: Chart generation and visualization
- **Noto Sans CJK JP**: Font for Japanese character support

### Font Configuration

The app automatically configures Japanese font support to display international content titles properly. If you encounter font warnings, ensure the Japanese font installation completed successfully.

### File Structure

```
Netflix-usage-analyzer/
├── netflix-web-analyzer.py    # Main Streamlit application
├── requirements.txt           # Python dependencies
├── install_japanese_font.sh   # Font installation script
├── .gitignore                # Git ignore rules
├── README.md                 # This file
└── .venv/                    # Virtual environment (created after setup)
```

## Troubleshooting

### Common Issues

**Font Warnings for Japanese Characters**:
```bash
# Reinstall fonts and refresh cache
sudo apt-get install fonts-noto-cjk
fc-cache -f -v
```

**Import Errors**:
```bash
# Ensure virtual environment is activated
source .venv/bin/activate
pip install -r requirements.txt
```

**CSV Upload Issues**:
- Ensure you're uploading the correct `ViewingActivity.csv` file from Netflix
- Check that the file isn't corrupted or empty
- Verify the CSV has the expected columns: Title, Start Time, Duration, Profile Name, Device Type

### Performance Tips

- For large datasets, consider filtering to smaller date ranges
- Use higher minimum hours threshold to reduce pie chart complexity
- Exclude content you're not interested in analyzing

## Privacy & Security

- **Local Processing**: All data analysis happens locally on your machine
- **No Data Upload**: Your Netflix data never leaves your computer
- **No Tracking**: The app doesn't collect or transmit any personal information

## Contributing

1. Fork the repository at [https://github.com/maxmazzeschi/Netflix-usage-analyzer](https://github.com/maxmazzeschi/Netflix-usage-analyzer)
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and commit: `git commit -am 'Add feature'`
4. Push to the branch: `git push origin feature-name`
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Uses [Noto fonts](https://fonts.google.com/noto) for international character support
- Inspired by the need to understand personal Netflix viewing patterns

---

**Note**: This tool is for personal use only. Make sure to comply with Netflix's Terms of Service when using your viewing data.