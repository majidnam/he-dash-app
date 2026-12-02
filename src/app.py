# Import third-party dependencies
from dash import Dash

# Local application imports
from contents import initial_screen

# App
app = Dash(__name__, suppress_callback_exceptions=True)

app.layout = initial_screen.get_layout()

# Run app
if __name__ == "__main__":
    app.run(debug=True)
