# Import third-party dependencies from the Python Standard Library
from pathlib import Path
import re

# Load visualisations from the 'data_visualisations' folder
def load_visualisations():

    visualisation_dict = {}
    nested_visualisation_dict = {}

    explanatory_vars = ["subject", "country", "provider", "qualification", "mode", "skill", "other"]
    for var in explanatory_vars:
        var_visualisation_dict = {}
        nested_visualisation_dict[var] = var_visualisation_dict

    path = Path('data_visualisations')
    for child in path.iterdir():
        visualisation_name = str(child)
        visualisation_name_list = visualisation_name.split("/")
        if len(visualisation_name_list) == 2:
            visualisation_name = visualisation_name_list[1]  # Get visualisation name
        visualisation_json=None
        try:
            with open(f"data_visualisations/{visualisation_name}", "r") as visualisation_file:
                visualisation_json = visualisation_file.read()  # Get visualisation

        except:
            print(f"Error occurred when attempting to open the file: {visualisation_name}")

        # Add to dictionary which contains all visualisation JSON representation files as values with their names as keys
        visualisation_dict[visualisation_name] = visualisation_json

        # Add to a separate nested dictionary
        var = ""  # Used to describe the explanatory variable for each visualisation, and is extracted from the visualisation file's
        # name.
        visualisation_type = -1  # The 'visualisation_type' variable is assigned based on the type of visualisation

        if re.search("grads_subject_fig", visualisation_name):
            var = "subject"
            visualisation_title="Number of graduates by subject area"
            visualisation_type = 0

        elif re.search("_subject_fig", visualisation_name):
            var = visualisation_name.split("_")[1]
            visualisation_title = "Number of graduates by category (grouped by subject area)"
            visualisation_type = 0

        elif re.search("_count_range", visualisation_name):
            var = visualisation_name.split("_")[0]
            visualisation_title = "Number of graduates by category (estimated totals)"
            visualisation_type = 1

        elif re.search("salary_stacked_fig", visualisation_name):
            var = "subject"
            visualisation_title = "Salary band distribution by subject area (stacked)"
            visualisation_type = 2

        elif re.search("stacked_", visualisation_name) and re.search("_fig", visualisation_name):
            var = visualisation_name.split("_")[1]
            visualisation_title = "Salary band distribution by category and subject area (stacked)"
            visualisation_type = 2

        elif re.search("subject_facet_fig", visualisation_name):
            var = "subject"
            visualisation_title = "Salary band distribution by subject area (facet)"
            visualisation_type = 3

        elif re.search("_facet_fig", visualisation_name):
            var = visualisation_name.split("_")[0]
            visualisation_title = "Salary band distribution by category and subject area (facet)"
            visualisation_type = 3

        elif re.search("salary_range_fig", visualisation_name):
            var = "subject"
            visualisation_title = "Salary band distribution by subject area (estimated totals)"
            visualisation_type = 4

        elif re.search("_range_fig", visualisation_name):
            var = visualisation_name.split("_")[0]
            visualisation_title = "Salary band distribution by category (estimated totals)"
            visualisation_type = 4

        # For additional visualisations which may be created during analysis which don't neatly fit into the six categories
        # above. The code below will use the visualisation's file name as the display title. However, all visualisations should be
        # given a suitable display title.
        else:
            var = "other"
            visualisation_title = visualisation_name
            visualisation_type = 5

        # nested_visualisation_dict is a nested dictionary.
        # In the outer dictionary, the key is 'var': a variable which describes the explanatory variable, while the
        # value is another dictionary.
        # In the inner dictionary, the key is 'visualisation_title': the name of the relevant visualisation. The value is a list
        # containing the following:
        #  - A number used to identify the type visualisation
        #  - The visualisation's name
        #  - A JSON representation of the visualisation

        nested_visualisation_dict[var][visualisation_title] = [visualisation_type, visualisation_name, visualisation_json]

    return visualisation_dict, nested_visualisation_dict

# Read licence text file
def read_licence():
    with open("../LICENSE.md", "r") as licence_file:
        licence_text = licence_file.read()
    return licence_text

# Read data licence and attribution statement (single text file)
def read_data_statement():
    with open("../DATA-ATTRIBUTION.md", "r") as data_attribution_file:
        data_attribution = data_attribution_file.read()
    return data_attribution