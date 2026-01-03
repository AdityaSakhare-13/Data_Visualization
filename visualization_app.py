import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

# Load data
users_df = pd.read_csv('users.csv')
submissions_df = pd.read_csv('Submissions.csv')

# Merge data on user_id
merged_df = pd.merge(submissions_df, users_df, on='user_id', how='left')

# Fill NaN values
merged_df['department'] = merged_df['department'].fillna('Unknown')
merged_df['claimed_score'] = pd.to_numeric(merged_df['claimed_score'], errors='coerce').fillna(0)
merged_df['ai_suggested_score'] = pd.to_numeric(merged_df['ai_suggested_score'], errors='coerce').fillna(0)

# Initialize Dash app
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

# Layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("AI-Driven Performance-Based Appraisal System Dashboard"),
            dcc.Dropdown(
                id='view-dropdown',
                options=[
                    {'label': 'Teacher View', 'value': 'teacher'},
                    {'label': 'HOD View', 'value': 'hod'}
                ],
                value='teacher',
                clearable=False
            ),
            html.Div(id='user-selector', children=[
                dcc.Dropdown(
                    id='user-dropdown',
                    options=[{'label': row['full_name'], 'value': row['user_id']} for _, row in users_df.iterrows()],
                    value=users_df['user_id'].iloc[0] if not users_df.empty else None,
                    clearable=False
                )
            ])
        ], width=12)
    ]),
    dbc.Row([
        dbc.Col([dcc.Graph(id='bar-chart')], width=6),
        dbc.Col([dcc.Graph(id='donut-chart')], width=6)
    ]),
    dbc.Row([
        dbc.Col([dcc.Graph(id='pie-chart')], width=6),
        dbc.Col([dcc.Graph(id='histogram-chart')], width=6)
    ])
], fluid=True)

# Callbacks
@app.callback(
    Output('user-selector', 'children'),
    Input('view-dropdown', 'value')
)
def update_user_selector(view):
    if view == 'teacher':
        return [
            dcc.Dropdown(
                id='user-dropdown',
                options=[{'label': row['full_name'], 'value': row['user_id']} for _, row in users_df.iterrows()],
                value=users_df['user_id'].iloc[0] if not users_df.empty else None,
                clearable=False
            )
        ]
    else:
        return html.Div("HOD View: Aggregated Data")

@app.callback(
    [Output('bar-chart', 'figure'),
     Output('donut-chart', 'figure'),
     Output('pie-chart', 'figure'),
     Output('histogram-chart', 'figure')],
    [Input('view-dropdown', 'value'),
     Input('user-dropdown', 'value')]
)
def update_charts(view, user_id):
    if view == 'teacher':
        user_data = merged_df[merged_df['user_id'] == user_id].copy()
        if user_data.empty:
            # Get user info for display
            user_info = users_df[users_df['user_id'] == user_id]
            user_name = user_info['full_name'].iloc[0] if not user_info.empty else "Unknown User"
            
            # Create empty figures with informative titles
            empty_fig = go.Figure()
            empty_fig.add_annotation(
                text=f"No submission data available for {user_name}",
                xref="paper", yref="paper",
                x=0.5, y=0.5, xanchor='center', yanchor='middle',
                showarrow=False, font=dict(size=16)
            )
            empty_fig.update_layout(title=f"No Data Available for {user_name}")
            
            return empty_fig, empty_fig, empty_fig, empty_fig

        # Bar Chart: Status counts
        status_counts = user_data['status'].value_counts()
        bar_fig = px.bar(status_counts, x=status_counts.index, y=status_counts.values,
                         title=f"Submission Status for {user_data['full_name'].iloc[0]}",
                         labels={'x': 'Status', 'y': 'Count'})

        # Donut Chart: Score distribution
        if user_data['ai_suggested_score'].nunique() == 1:
            # If only one unique score, show it directly
            donut_fig = go.Figure(data=[go.Pie(labels=[f"Score: {user_data['ai_suggested_score'].iloc[0]}"], values=[1], hole=.3,
                                               title=f"AI Suggested Score for {user_data['full_name'].iloc[0]}")])
        else:
            score_bins = pd.cut(user_data['ai_suggested_score'], bins=5)
            score_counts = score_bins.value_counts()
            donut_fig = go.Figure(data=[go.Pie(labels=score_counts.index.astype(str), values=score_counts.values, hole=.3,
                                               title=f"AI Suggested Score Distribution for {user_data['full_name'].iloc[0]}")])
        donut_fig.update_traces(textinfo='percent+label')

        # Pie Chart: Rule ID distribution
        rule_counts = user_data['rule_id'].value_counts()
        pie_fig = px.pie(rule_counts, names=rule_counts.index, values=rule_counts.values,
                         title=f"Rule ID Distribution for {user_data['full_name'].iloc[0]}")

        # Histogram: Score distribution
        hist_fig = px.histogram(user_data, x='ai_suggested_score',
                                title=f"AI Suggested Score Distribution for {user_data['full_name'].iloc[0]}",
                                labels={'ai_suggested_score': 'Score'})

    else:  # HOD View
        # Aggregate by department
        dept_data = merged_df.groupby('department').agg({
            'ai_suggested_score': 'mean',
            'status': 'count',
            'user_id': 'nunique'
        }).reset_index()

        # Bar Chart: Average score by department
        bar_fig = px.bar(dept_data, x='department', y='ai_suggested_score',
                         title="Average AI Suggested Score by Department",
                         labels={'department': 'Department', 'ai_suggested_score': 'Avg Score'},
                         animation_frame=None)

        # Donut Chart: User count by department
        donut_fig = go.Figure(data=[go.Pie(labels=dept_data['department'], values=dept_data['user_id'], hole=.3,
                                           title="User Count by Department")])

        # Pie Chart: Status distribution across all
        status_counts = merged_df['status'].value_counts()
        pie_fig = px.pie(status_counts, names=status_counts.index, values=status_counts.values,
                         title="Overall Submission Status Distribution")

        # Histogram: Score distribution
        hist_fig = px.histogram(merged_df, x='ai_suggested_score',
                                title="AI Suggested Score Distribution",
                                labels={'ai_suggested_score': 'Score'})

    return bar_fig, donut_fig, pie_fig, hist_fig

if __name__ == '__main__':
    app.run(debug=True)
