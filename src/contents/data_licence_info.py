# Import third-party dependencies
from dash import html, dcc

# Local application imports
from utils import filereader

def get_layout():
    data_statement_text = filereader.read_data_statement()

    layout = html.Div(id="data-licence", className="base", children=[

        html.Hgroup(id="data-licence-header", className="initial-header", children=[
            dcc.Button(id="back-button-licence", className="back-button", children="Back"),
            html.H1(className="initial-header-text", children="Graduate Salary Data")
        ]),
        html.Div(id="data-license-div", className="licence-div", children=[
            html.H2(children="Data Attribution and Licence"),
            html.Div(id="data-licence-info", className="data-licence-info", children=[
                dcc.Markdown(className="data-licence-info-text", children=data_statement_text)
            ]),
        ])
    ])
    return layout