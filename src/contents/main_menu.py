# Import third-party dependencies
from dash import callback, ctx, dcc, html, Input, Output, State
import plotly.io as pio

# Local application imports
import utils.filereader as filereader

# Read files
visualisation_dict, nested_visualisation_dict = filereader.load_visualisations()

# Layout: main menu
main_menu_intro = html.Div(className="main-menu-intro", children=[
    '''
    This exploratory data analysis investigates the salaries earned by graduates with a permanent UK address who 
    were in full-time employment in the UK approximately 15 months after their graduation, alongside a range of factors 
    which relate to either their studies or employment.
    ''',
    html.Br(),
    html.Br(),
    '''
    These factors are linked on the left sidebar.
    '''
])
layout = (html.Div(id="main-menu", className="base", children=[
            html.Hgroup(id="main-menu-header", className="main-menu-header", children=[
                dcc.Button(id="back-button-main", className="back-button", children="Back"),
                html.H1(className="main-menu-header-text", children="Graduate Salary Data")
            ]),
            html.Div(id="main-menu-body", className="main-menu-body", children=[
                html.Nav(id="main-menu-sidebar", className="main-menu-sidebar", children=[
                    dcc.Button(id="all-button", className="main-menu-button", children="All", disabled=True),
                    dcc.Button(id="intro-button", className="main-menu-button", children="About"),
                    dcc.Button(id="subject-area-button", className="main-menu-button",
                               children="Subject area of degree"),
                    dcc.Button(id="country-button", className="main-menu-button", children="Country of provider"),
                    dcc.Button(id="provider-button", className="main-menu-button", children="Provider type"),
                    dcc.Button(id="qualification-button", className="main-menu-button",
                               children="Level of qualification obtained"),
                    dcc.Button(id="mode-button", className="main-menu-button", children="Mode of former study"),
                    dcc.Button(id="skill-button", className="main-menu-button", children="Skill group"),
                ]),
                html.Div(id="main-display", className="main-display", children=[
                    html.H2(id="visualisation-title", className="visualisation-title", hidden=True, children=[]),
                    html.Div(id="visualisation-dropdown", className="visualisation-dropdown", hidden=True, children=[]),
                    html.Div(id="visualisation-display", className="visualisation-display", children= main_menu_intro)
                    ]),
                ]),
            ]))

# Interactivity: main menu (data visualisation selection)
@callback(
    Output("visualisation-dropdown", "children"),
    Output("visualisation-dropdown", "hidden"),
    Output("visualisation-display", "children"),
    Output("visualisation-title", "children"),
    Output("visualisation-title", "hidden"),
    Input("all-button", "n_clicks", allow_optional=True),
    Input("intro-button", "n_clicks", allow_optional=True),
    Input("subject-area-button", "n_clicks", allow_optional=True),
    Input("country-button", "n_clicks", allow_optional=True),
    Input("provider-button", "n_clicks", allow_optional=True),
    Input("qualification-button", "n_clicks", allow_optional=True),
    Input("mode-button", "n_clicks", allow_optional=True),
    Input("skill-button", "n_clicks", allow_optional=True),
    Input("dropdown-element", "value", allow_optional=True),
    State("visualisation-title", "children", allow_optional=True),
    prevent_initial_call=True
    )
def show_visualisation(button1, button2, button3, button4, button5, button6, button7, button8, dropdown_value,
               current_visualisation_title):

    if ctx.triggered_id == "all-button":
        # This button is currently disabled
        pass

    elif ctx.triggered_id == "intro-button":
        display_visualisation = main_menu_intro
        return [], True, display_visualisation, [], True

    # Set correct titles and default dropdown selection for all buttons when clicked
    elif ctx.triggered_id == "subject-area-button":
        dropdown_value = "Number of graduates by subject area"  # "grads_subject_fig"
        current_visualisation_title = "Subject area of degree"

    elif ctx.triggered_id == "country-button":
        dropdown_value = "Number of graduates by category (grouped by subject area)"  # "grads_country_subject_fig"
        current_visualisation_title = "Country of provider"

    elif ctx.triggered_id == "provider-button":
        current_visualisation_title = "Provider type"
        dropdown_value = "Number of graduates by category (grouped by subject area)"  # "grads_provider_subject_fig"

    elif ctx.triggered_id == "qualification-button":
        current_visualisation_title = "Level of qualification obtained"
        dropdown_value = "Number of graduates by category (grouped by subject area)"  # "grads_qualification_subject_fig"

    elif ctx.triggered_id == "mode-button":
        current_visualisation_title = "Mode of former study"
        dropdown_value = "Number of graduates by category (grouped by subject area)"  # "grads_mode_subject_fig"

    elif ctx.triggered_id == "skill-button":
        current_visualisation_title = "Skill group"
        dropdown_value = "Number of graduates by category (grouped by subject area)"  # "grads_skill_subject_fig"

    if ctx.triggered_id:  # For all triggers (both button click and dropdown selection)

        title_to_key_dict = {
            "Subject area of degree": "subject",
            "Country of provider": "country",
            "Provider type" : "provider",
            "Level of qualification obtained" : "qualification",
            "Mode of former study" : "mode",
            "Skill group" : "skill"
        }

        # If no visualisation-title element has been set, the triggered button's details are converted to dictionary key.
        # (This option required when making a button selection for the first time).
        if len(current_visualisation_title) == 0:
            relevant_key = ctx.triggered_id.split("-")[0]
        else:
        # The current visualisation-title is converted using the title-to-option dict above, to get the key to the outer
        # dictionary in nested_visualisation_dict. (This option required for dropdown selection, when no button is clicked/
        # triggered).
            relevant_key = title_to_key_dict.get(current_visualisation_title)

        inner_dict = nested_visualisation_dict.get(relevant_key)

        visualisation_file = inner_dict.get(dropdown_value)[2]
        visualisation = pio.from_json(value=visualisation_file, output_type="Figure")
        display_visualisation = dcc.Graph(figure=visualisation)

        # Update the displayed dropdown element, as options in dropdown must correspond to button selected
        display_title_list = []
        file_title_list = []
        for key, value in nested_visualisation_dict.get(relevant_key).items():
            visualisation_display_title = key
            display_title_list.append(visualisation_display_title)

            visualisation_file_title = value[1]
            file_title_list.append(visualisation_file_title)

        dropdown = dcc.Dropdown(id = "dropdown-element", options=display_title_list, placeholder="Select visualisation to view")

        hidden_dropdown, hidden_title = False, False

    return dropdown, hidden_dropdown, display_visualisation, current_visualisation_title, hidden_title