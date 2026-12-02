# Import third-party dependencies
from dash import html, dcc

# Local application imports
from utils import filereader

def get_layout():
    licence_text = filereader.read_licence()

    layout = html.Div(id="license", className="base", children=[
        html.Hgroup(id="licence-header", className="initial-header", children=[
            dcc.Button(id = "back-button-licence", className="back-button", children="Back"),
            html.H1(className="initial-header-text", children="Graduate Salary Data")
        ]),
        html.Div(id="license-div", className="licence-div", children=[
            html.H2(children="This Application's Licence"),
            html.Div(id="licence-1", className="single-licence-container", children=[
                dcc.Markdown(className="licence-intro", children='''
                      This project is licenced under the terms of the BSD 3-Clause Licence. Please see full licence text
                       below.

                       This licence applies to the source code and analysis in this Dash application project.

                      Note: Third-party dependencies as well as the data used in this application, are licenced under 
                      the terms of separate licences.
                      '''),
                dcc.Markdown(className="licence-text", children=licence_text)
            ]),
        ])
    ])
    return layout