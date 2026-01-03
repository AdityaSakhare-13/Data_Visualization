# AI-Driven Performance-Based Appraisal System Dashboard

This is a Python-based web application built with Plotly Dash for visualizing data from an AI-Driven Performance-Based Appraisal System for faculty appraisal. The dashboard provides interactive visualizations including bar charts, donut charts, pie charts, and histograms, tailored for Teacher and HOD (Head of Department) views.

## Features

- **Two View Modes**:
  - **Teacher View**: Displays personal data for individual users (faculty/staff) using user_id, full_name, email, and other attributes.
  - **HOD View**: Shows aggregated data by department for authority figures.

- **Interactive Charts**:
  - Bar Chart
  - Donut Chart
  - Pie Chart
  - Histogram

- **Data Sources**:
  - `users.csv`: Contains user details like user_id, full_name, email, role, department, designation, created_at.
  - `Submissions.csv`: Contains submission data like submission_id, user_id, rule_id, document_name, claimed_score, ai_suggested_score, status, updated_at, etc.

## Installation

1. Ensure Python 3.13 or higher is installed.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Run the application:
   ```
   python visualization_app.py
   ```
4. Open your browser and go to `http://127.0.0.1:8050/`.

## Usage

1. Select the view mode (Teacher or HOD) from the dropdown.
2. For Teacher View, select a user from the dropdown to view their personal charts.
3. For HOD View, aggregated charts by department are displayed.
4. Interact with the charts for detailed insights.

## Chart Descriptions

### Teacher View Charts

- **Bar Chart**: Shows the count of submission statuses (e.g., AI_Verified, Rejected_Identity) for the selected user.
- **Donut Chart**: Displays the distribution of AI suggested scores in bins (e.g., score ranges) for the selected user.
- **Pie Chart**: Illustrates the distribution of rule IDs used in submissions for the selected user.
- **Histogram**: Plots AI suggested scores over time (updated_at dates) for the selected user.

### HOD View Charts

- **Bar Chart**: Displays the average AI suggested score per department.
- **Donut Chart**: Shows the count of unique users per department.
- **Pie Chart**: Represents the overall distribution of submission statuses across all submissions.
- **Histogram**: Shows the distribution of AI suggested scores across all submissions.

## Project Context

This dashboard is part of an AI-Driven Performance-Based Appraisal System for faculty appraisal, as described in the PDF "AI-Driven Performance-Based Appraisal System with Real-Time Analytics and Compliance Management.pdf". It automates document verification, scoring, and provides role-based dashboards for transparency and efficiency.

## Technologies Used

- **Python**: Core language.
- **Dash**: Web framework for building the dashboard.
- **Plotly**: For creating interactive charts.
- **Pandas**: Data manipulation and analysis.
- **Dash Bootstrap Components**: For styling.

## Integration

The code can be integrated into other web applications by converting the Dash app into a component or mounting it under a specific route in a Flask/Django app.

## License

This project is for educational purposes as part of the SVPM College of Engineering academic project.
