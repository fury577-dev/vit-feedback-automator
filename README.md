# VIT Chennai Course Feedback Automator

A Python-based utility to automate the tedious end-semester feedback process on the VTOP portal. 

## Features
- **Intelligent Selection:** Automatically identifies "Excellent" rating metrics (Value 5) using DOM inspection.
- **Human-Like Simulation:** Implements slight delays and JavaScript-based clicks to ensure stability.
- **Manual Control:** Handles login and CAPTCHA manually to ensure user security and session persistence.
- **Universal Mode:** Fallback logic for unconventional rating structures.

## Installation

### Prerequisites
- Python 3.8+
- Chromium / Google Chrome
- ChromeDriver (version matching your browser)

### Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/vit-feedback-automator.git
   cd vit-feedback-automator
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the script:
   ```bash
   python3 vit_feedback.py
   ```
2. A browser window will open. **Log in to VTOP** manually and solve any CAPTCHAs.
3. Navigate to the **End Semester Curriculum & Course Feedback** page.
4. Click on **Post Feedback** for any course.
5. In your terminal, type `run` and press Enter.
6. Review the auto-filled form and click **Submit**.
7. Repeat for all courses!

## Disclaimer
This tool is for educational purposes only. Users are responsible for their own submissions.

## License
MIT
