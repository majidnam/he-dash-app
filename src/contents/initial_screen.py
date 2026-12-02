# Import third-party dependencies
from dash import callback, ctx, html, dcc, Input, Output

# Local application imports
from src.contents import data_licence_info, licence_info, main_menu


# Layout: initial screen
def get_layout():
    layout = html.Div(id = "base-container", className = "base", children=[
        html.Div(id = "initial-header", className = "initial-header", children = [
            html.Hgroup(id = "initial-headings", className="initial-headings", children=[
                html.H1(className="initial-header-text", children="Graduate Salary Data"),
                html.H2(className="initial-header-text", children="Results of an exploratory data analysis of graduate salary data from 2017/18."),
            ])
        ]),
        html.Nav(id="initial-nav", className="initial-nav", children=[
            html.P(children="To proceed, please select an option below."),
            dcc.Button("Main Menu", id="nav-button-1",  className="initial-main-button"),
            dcc.Button("Data Attribution and Licence Details", id="nav-button-2", className="initial-button"),
            dcc.Button("Project Licence Details", id="nav-button-3", className="initial-button"),
        ]),
    ])
    return layout

# Interactivity: Initial screen
@callback(
    Output("base-container", "children"),
    Input("nav-button-1", "n_clicks", allow_optional=True),
    Input("nav-button-2", "n_clicks", allow_optional=True),
    Input("nav-button-3", "n_clicks", allow_optional=True),
    Input("back-button-licence", "n_clicks", allow_optional=True),
    Input("back-button-data-licence", "n_clicks", allow_optional=True),
    Input("back-button-main", "n_clicks", allow_optional=True),  # This is in the main menu
    prevent_initial_call=True
    )
def navigate(button1, button2, button3, button4, button5, button6):
    layout = None
    if ctx.triggered_id == "nav-button-3":
        # Display layout containing licence information
        layout = licence_info.get_layout()

    elif ctx.triggered_id == "nav-button-2":
        # Display layout containing information about data attribution and licence
        layout= data_licence_info.get_layout()

    elif ctx.triggered_id == "nav-button-1":
        # Display main menu
        layout = main_menu.layout

    elif ctx.triggered_id in ["back-button-licence", "back-button-data-licence", "back-button-main"]:
        # Back to initial screen
        layout = get_layout()

    return layout