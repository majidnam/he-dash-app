# Import third-party dependencies from the Python standard library
import re

# Import other third-party dependencies
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.io as pio

# This .py file is used to generate Plotly visualisations and convert
# and write these to the 'src/data_visualisations' folder, enabling
# them to be used in the Dash application.
#
# Most of the work and source code in this .py file had originally
# been completed in a .ipynb file in a separate repository,
# `he-data-eda`, where it was used in an exploratory data analysis
# (EDA) of the same data set.
#
# However, as this current .py file (make_visualisations.py) is mainly
# used for the creation of data visualisations, rather than EDA
# generally, it does not contain some of the content in the other
# repository. For example, it does not show all the EDA that was
# conducted in the other repository, and does not include most written
# EDA insights. In addition, the contents in the other repository which
# have been used in this .py file may have been changed. Please see
# the README.md file for further details.

### Data set attribution ###
# This project uses data from HESA (Higher Education Statistics Agency,
# website: www.hesa.ac.uk) under a
# Creative Commons Attribution 4.0 International License (CC BY 4.0)
# (https://creativecommons.org/licenses/by/4.0/). The licence's legal
# code is available at
# https://creativecommons.org/licenses/by/4.0/legalcode.
#
# The data was obtained from HESA via the following webpage:
# https://www.hesa.ac.uk/data-and-analysis/graduates/table-30,
# using the 'Download source data (zip)' link on the webpage:
# https://www.hesa.ac.uk/data-and-analysis/graduates/table-30.zip.
#
# The title of the data set is: 'UK permanent address graduates in
# full-time paid employment in the UK by subject area of degree, salary
# band, country of provider, provider type, level of qualification
# obtained, mode of former study, skill group, work population marker
# and academic year'.
#
# I have applied transformations to the data used in this .py file -
# these transformations are also shown or stated within this .py file.
#
# Please also refer to the project's README.md document for further
# data attribution and licence information.

## Import data

# Import data from the data set, including only subject areas of
# interest. The following subject areas are relevant to this analysis:
# physical sciences, mathematical sciences, engineering and technology,
# computing, and architecture, building and planning.
#
# The source data includes tables for a range of academic years - only
# data for academic year 2017/18 is used below. The source data file
# was downloaded as 'table-30.zip' and unzipped. One of the included
# .csv files, named 'table-30-2017-18.csv', was moved/ copied to a new
# 'data' folder, and read below.
subject_rows_salary = range(134684, 256334)  # Rows containing data about subject areas of interest
header = 13  # Header row index
df = pd.read_csv(
        '../../../data/table-30-2017-18.csv',
        skiprows = lambda x: x not in subject_rows_salary and x != header,
        low_memory= False)

# ## Transformations and data subsets

# ### Cleaning variables

# #### Cleaning column names
df_renamed = df.copy()

df_renamed.columns

for col in df_renamed.columns:
    new_col = col.lower()
    new_col = new_col.replace(" ", "_")
    df_renamed = df_renamed.rename(columns = {col: new_col})

# print(df_renamed.columns)

# #### Cleaning `subject_area_of_degree` categories
# for subject_area in df_renamed["subject_area_of_degree"].unique():
    #print(subject_area)

for subject_area in df_renamed["subject_area_of_degree"].unique():
    new_subject_area = re.sub(r"\d+", "", subject_area)
    new_subject_area = new_subject_area.strip()
    df_renamed["subject_area_of_degree"] = (
        df_renamed["subject_area_of_degree"]
        .replace({subject_area : new_subject_area}))

# print(df_renamed["subject_area_of_degree"].unique())

# ### Data type conversions

# df_renamed.info()

# #### Converting `salary_band` to pandas categorical data type

# This ensures salary bands are ordered automatically, for example in plots
df_renamed["salary_band"] = df_renamed["salary_band"].astype("category")
df_renamed["salary_band"] = (df_renamed["salary_band"]
                             .array
                             .reorder_categories(
                                 ["Less than £15,000",
                                  "£15,000 - £17,999",
                                  "£18,000 - £20,999",
                                  "£21,000 - £23,999",
                                  "£24,000 - £26,999",
                                  "£27,000 - £29,999",
                                  "£30,000 - £32,999",
                                  "£33,000 - £35,999",
                                  "£36,000 - £38,999",
                                  "£39,000 - £41,999",
                                  "£42,000 - £44,999",
                                  "£45,000 - £47,999",
                                  "£48,000 - £50,999",
                                  "£51,000+",
                                  "Total"
                                  ]))
df_renamed["salary_band"] = df_renamed["salary_band"].array.set_ordered(True)
df_renamed["salary_band"].array.categories

# #### Converting `skill_group` to pandas categorical data type

df_renamed["skill_group"] = df_renamed["skill_group"].astype("category")
df_renamed["skill_group"] = (df_renamed["skill_group"]
                             .array
                             .reorder_categories(
                                 ["Low skilled",
                                  "Medium skilled",
                                  "High skilled",
                                  "All"
                                  ]))
df_renamed["skill_group"] = df_renamed["skill_group"].array.set_ordered(True)
df_renamed["skill_group"].array.categories

# #### Converting `percent` to a numeric data type

def convert_percent(x):
    if isinstance(x, float):  # To handle NaN values
        return x
    elif isinstance(x, str):  # Remove % symbol from non-NaN values
        new_x = re.sub("%", "", x)
        new_x = int(new_x)
        return new_x

df_renamed["percent"] = df_renamed["percent"].apply(convert_percent)
df_renamed["percent"] = df_renamed["percent"].astype("Int64")  # Convert to nullable integer type to hold pandas <NA> values alongside integers

# #### Converting `academic_year` to a numeric data type

# Representing academic_year in date format
df_renamed["academic_year"] = (df_renamed["academic_year"]
                               .str
                               .replace("2017/18", "2017"))  # Replace the academic year's year range with its start year
df_renamed["academic_year"] = (df_renamed["academic_year"]
                               .astype("datetime64[ns]"))
df_renamed["academic_year"] = (df_renamed["academic_year"]
                               .apply(lambda x: x.year))  # Keep only the year of the date object
#df_renamed.info()

# ### Dropping `academic_year`

# As all records have the same `academic_year`, this is dropped below.
df_filtered = df_renamed.copy()
df_filtered = df_filtered.drop(columns = "academic_year")
#df_filtered.info()

# ### Total graduates

# #### Total graduates for each `subject_area_of_degree`

# The total number of graduates (rounded to the nearest multiple of 5)
# for each `subject_area_of_degree` value can be extracted from the
# original data set as shown below.
#
# Unfortunately, a single rounded value to show the total number of
# graduates across only the five `subject_area_of_degree` values which
# have been included in this analysis cannot be extracted directly from
# the original data set.
total_grads_df = df_renamed.copy()
total_grads_df = total_grads_df.drop(columns = "academic_year")

total_grads_by_subject = total_grads_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')

# #### Estimated total number of graduates

# An estimate of the total number of graduates across all
# `subject_area_of_degree` values, i.e. the range of values that the
# total falls within, can be derived using knowledge of the rounding
# methodology that was used by HESA (see
# https://www.hesa.ac.uk/about/regulation/data-protection/rounding-and-suppression-anonymise-statistics).
total_grads_by_subject["lower_number_value"] \
    = total_grads_by_subject["number"] - 2
total_grads_by_subject["upper_number_value"] \
    = total_grads_by_subject["number"] + 2


lower_total = total_grads_by_subject["lower_number_value"].sum()
upper_total = total_grads_by_subject["upper_number_value"].sum()
# print(f"Total number of graduates falls within the range: "
#      f"{lower_total} - {upper_total}")

# ### Deleting rows with no graduates

# We cannot be certain that rows where `number` is 0 correspond to any
# graduates at all,  unless `percent` values are greater than 0. Rows
# with a `Number` of 0 and `Percent` of 0 can therefore be dropped.
# However, as all `number` values fewer than 2.5 had been rounded down
# to 0, some of these rows will correspond to 1 or 2 graduates (but
# will still be dropped regardless).
zero_percent_and_num = df_filtered.query('number == 0 & percent == "0%"')
df_filtered = df_filtered.drop(index = zero_percent_and_num.index)
df_filtered = df_filtered.sort_values(by = "number", ascending = True)
#print(len(df_filtered))
#df_filtered.head()

# Additionally, rows with a `number` of 0 and `percent` value of NA are
# dropped below. Assuming that `percent` values of 0% have also been
# suppressed if they meet the suppression criteria, we cannot be sure that
# the `percent` value is not 0% for these rows.
nan_percent_zero_num = df_filtered[(df_filtered["percent"].isna())
                                   & (df_filtered["number"] == 0)]
df_filtered = df_filtered.drop(index = nan_percent_zero_num.index)
#print(len(df_filtered))

# ### Subset with distinct rows

# For the purposes of this analysis, the explanatory variables will be
# all variables except for `number`, `percent`, and `salary_band`.

# #### Removing rows with 'All'

# A subset of the DataFrame is extracted below. This has a distinct
# value in each of the explanatory variable columns, i.e. a value other
# than 'All' (`salary_band` values may still be 'Total', so subsets
# will still exist within the resulting DataFrame).
distinct_df = df_filtered.copy()

# Columns containing 'All' values
cols = distinct_df.columns.to_list()
#print(cols[0:7])

# Delete rows with a value of 'All'
for col in distinct_df[cols[0:7]]:
    rows_delete = distinct_df.iloc[distinct_df[col] == "All"]
    distinct_df = distinct_df.drop(index = rows_delete.index)

# print(f"There are now {distinct_df.shape[0]} rows and"
#      f" {distinct_df.shape[1]} columns")

# #### Removing rows with 'Paid employment is most important activity'
# value

# Additionally, the DataFrame will include graduates who stated that
# paid employment was their most important activity, as well as those
# who did not.

# Delete rows with a value of 'Paid employment is most important activity'
most_important_activity\
    = distinct_df.iloc[distinct_df["work_population_marker"]
                       == "Paid employment is most important activity"]
distinct_df = distinct_df.drop(index = most_important_activity.index)

# As all remaining graduates have the same value for
# work_population_marker, this column can now be dropped
# print(distinct_df["work_population_marker"].value_counts(dropna = False))
distinct_df = distinct_df.drop(columns = "work_population_marker")

# print(f"There are now {distinct_df.shape[0]} rows "
#      f"and {distinct_df.shape[1]} columns")

# #### Removing rows with 'All undergraduate' and 'All postgraduate' values

# To safely drop the values, 'All undergraduate' values under
# `level_of_qualification_obtained` should add up to
# 'Undergraduate other' and 'First degree', and 'All postgraduate'
# records should add up to the number of postgraduate taught and
# postgraduate research degrees. This is the case, as can be seen
# below. There are only a few minor differences between a few of the
# values shown below, which are likely due to rounding.

distinct_df["level_of_qualification_obtained"].value_counts()
qualification_totals = df_filtered.copy()

qualification_totals = qualification_totals.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')
# print(len(qualification_totals))

for subject_area in qualification_totals["subject_area_of_degree"].unique():
    subject_qualification_totals \
        = qualification_totals[
        qualification_totals["subject_area_of_degree"] == subject_area]

    total_undergrad = 0
    total_postgrad = 0
    i = 0
    while i < len(subject_qualification_totals):
        row = subject_qualification_totals.iloc[i]
        if (row["level_of_qualification_obtained"] in
                ["Other undergraduate", "First degree"]):
            total_undergrad += row["number"]
        elif (row["level_of_qualification_obtained"] in
              ["Postgraduate (taught)", "Postgraduate (research)"]):
            total_postgrad += row["number"]
        i += 1

    # print(subject_area)
     # print(f"total undergrad: {total_undergrad}, "
     #      f"'All undergraduate' : "
     #      f"{subject_qualification_totals[
     #          subject_qualification_totals["level_of_qualification_obtained"]
     #          == "All undergraduate"]["number"]}")
     # print(f"total postgrad: {total_postgrad}, "
     #    f"'All postgraduate' : "
     #      f"{subject_qualification_totals[
     #          subject_qualification_totals["level_of_qualification_obtained"]
     #          == "All postgraduate"]["number"]}")
    # print()

# Therefore, these rows can be dropped from the subset.

# Removing rows with a value of either 'All undergraduate' or 'All postgraduate'
# in 'Level of qualification obtained'
all_undergrad = distinct_df.iloc[distinct_df["level_of_qualification_obtained"]
                                 == "All undergraduate"]
all_postgrad = distinct_df.iloc[distinct_df["level_of_qualification_obtained"]
                                == "All postgraduate"]
distinct_df = distinct_df.drop(index = all_undergrad.index)
distinct_df = distinct_df.drop(index = all_postgrad.index)

# print(f"There are now {distinct_df.shape[0]} rows and {distinct_df.shape[1]} columns")
# print(len(distinct_df))
# distinct_df.sort_values(by="number", ascending = False).head(10)

# #### Removing `salary_band` values of 'Total'

# Rows with a `salary_band` value of total can also be dropped, which
# will result in a DataFrame where none of the rows are a subset of any
# other.
individual_df = distinct_df.copy()
total_salary_rows = individual_df[individual_df["salary_band"] == "Total"]
individual_df = individual_df.drop(index = total_salary_rows.index)
#print(len(individual_df))

# ### Subset with distinct rows and `salary_band` values of 'Total'

# Distinct rows (i.e. with a distinct combination of values for all
# columns, except for `number`, `salary_band` and `percent`) with
# `salary_band` values of total are extracted below. This subset
# shows a single record for each 'group' of graduates, where a 'group'
# has a distinct combination of values in these columns.
#
total_df = distinct_df.iloc[distinct_df["salary_band"] == "Total"]
# print(len(total_df))

# for col in total_df.columns:
    #print(total_df[col].value_counts())
    #print()

# Sorting by the `number` value will reveal rows/ groups in approximate
# order of smallest to largest distinct groups (although `number`
# values are not a precise reflection of number of graduates due to
# rounding, this still provides an idea of relative order of groups).
total_df = total_df.sort_values(by = "number", ascending = False)
#total_df.head(10)

# The group with the largest number of graduates has approximately
# 4,555 graduates, while the group with the fewest has approximately 5
# (all figures rounded to the nearest multiple of 5, and note that
# groups with 1 or 2 graduates are not counted in these figures.)
# print(f"Number count: {total_df["number"].nunique()}, "
#      f"max: {total_df["number"].max()}, "
#      f"min: {total_df["number"].min()}")

# Group sizes (i.e. the `number` value) are given in the value counts
# below. A large number of groups are small in- q************ size, with many with only
# 5 graduates (all `number` values are rounded).
total_df["number"].value_counts(ascending=True)

# ## Explanatory variables

# Six explanatory variables have been identified.

# Plot settings
subject_palette_plotly = {
    "Engineering and technology" : px.colors.qualitative.Plotly[0],
    "Physical sciences" : px.colors.qualitative.Plotly[1],
    "Computing" : px.colors.qualitative.Plotly[2],
    "Architecture, building and planning" : px.colors.qualitative.Plotly[3],
    "Mathematical sciences" : px.colors.qualitative.Plotly[4]}

# Colours used for categories in the other explanatory variables
category_palette = ["#5bbfc2", "#f8ff9a", "#d5006b", "#2c00b9"]

# Colours used for subject_area_of_degree values in stacked plot
subject_stacked_palette = {"Engineering and technology" : "#8597b4",
                           "Physical sciences" : "#a09bb7",
                           "Computing" : "#dacfa4",
                           "Architecture, building and planning" : "#98af7e",
                           "Mathematical sciences" : "#d39e9f"}

# Plotting order for bars in bar plots
subject_area_order = ["Engineering and technology", "Computing",
                      "Architecture, building and planning",
                      "Physical sciences", "Mathematical sciences"]
salary_band_order = (total_grads_by_subject["salary_band"].array
                     .categories.tolist())
salary_band_order.remove("Total")

# Text/ annotations added to plots
number_info = ("All 'number' values have been rounded to the nearest multiple"
               " of 5.")
number_stacked_info = ("All 'number' values have been rounded to the nearest"
                       " multiple of 5.\nThe 'number' value for each bar in"
                       " the stack has been rounded individually to the "
                       "nearest multiple of 5.")
percent_info = "All 'percent' values have been rounded to the nearest 1%."

# ### `subject_area_of_degree`

total_grads_by_subject = total_grads_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')
total_grads_by_subject = total_grads_by_subject.drop(
    columns="work_population_marker")
# total_grads_by_subject.head()

grads_subject_fig = go.Figure()

grads_subject_fig = px.bar(
    total_grads_by_subject,
    x="subject_area_of_degree",
    y="number",
    color="subject_area_of_degree",
    width=800,
    height=500,
    color_discrete_map=subject_palette_plotly)

grads_subject_fig.update_layout(xaxis={'categoryorder': 'total descending'})

grads_subject_fig.update_layout(
    yaxis = dict(
        title = "number",
        showline=True,
        linewidth=1,
        linecolor="black",
        zerolinecolor="black",
        gridcolor="black",
        mirror=True),
    xaxis = dict(
        title = "subject_area_of_degree",
        showline=True,
        linewidth=1,
        linecolor="black",
        zerolinecolor="black",
        gridcolor="black",
        mirror=True),
    plot_bgcolor="white")

grads_subject_fig.update_traces(
    marker = dict(
        line = dict(
            width = 1, color = "black")))

grads_subject_fig.update_layout(
    title=dict(
        text=number_info,
        yref="container",
        y=0.01,
        xref="container",
        xanchor="left",
        x=0.1,
        font=dict(size=14)),
    margin=dict(b=180))

pio.write_json(
        fig=grads_subject_fig,
        file="../data_visualisations/grads_subject_fig",
        pretty=True,
        remove_uids=True)

# ### `country_of_provider`

# Only five `subject_area_of_degree` categories were extracted out of
# those available in the original data set by HESA. A total count of
# graduates for the remaining explanatory variables' categories, which
# only includes those graduates who have degrees within these five
# subject areas, has not been reported directly  as a `number` value
# in the original data set by HESA. Instead, counts of graduates split
# by both `subject_area_of_degree` category and each explanatory
# variable's categories have been reported in the data set. An example
# may be seen by viewing the DataFrame below, where counts of graduates
# are split by both `subject_area_of_degree` and `country_of_provider`.
#
# As each of these counts and remaining `number` values have been
# rounded to the nearest multiple of five, adding them
# up will compound the inaccuracies due to rounding.
grads_by_country_subject = total_grads_df.query(
    'country_of_provider != "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" & skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')
grads_by_country_subject = grads_by_country_subject.drop(
    columns="work_population_marker")
# grads_by_country_subject.head()

def grouped_bar_fig(df, column):
    fig = go.Figure()

    for subject_area in subject_area_order:
        subset_df = df[df["subject_area_of_degree"] == subject_area]  # Only data for given subject area is plotted
        fig.add_trace(
            go.Bar(
                name=subject_area,
                x=subset_df[column],
                y=subset_df["number"],
                marker_color=subject_palette_plotly.get(subject_area)))

    fig.update_traces(
        marker = dict(
            line = dict(
                width = 1, color = "black")))

    fig.update_layout(
        yaxis = dict(
            title = "number",
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black"),
        xaxis = dict(title = column,
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black"),
        plot_bgcolor="white",
        legend = dict(title = "subject_area_of_degree", borderwidth=1),
        bargroupgap=0.2,
        width=900,
        height=500)

    fig.update_layout(
        title=dict(
            text=number_info,
            yref="container",
            y=0.01,
            xref="container",
            xanchor="left",
            x=0.1, font=dict(size=14)),
        margin=dict(b=100))
    return fig

grads_country_subject_fig = grouped_bar_fig(
    grads_by_country_subject,
    "country_of_provider")
pio.write_json(
        fig=grads_country_subject_fig,
        file="../data_visualisations/grads_country_subject_fig",
        pretty=True,
        remove_uids=True)

# #### Estimating the total number of graduates by `country_of_provider`

# Estimates of the total number of graduates for each
# `country_of_provider` can be made using knowledge of the rounding
# methodology that was used by HESA.
def find_range(df, var):  # var = explanatory variable
    total_grads_by_cat = df.copy()
    # Up to 2 was either subtracted from, or added to, each raw value to
    # reach the nearest multiple of 5
    total_grads_by_cat["lower_number_value"] = total_grads_by_cat["number"] - 2
    total_grads_by_cat["upper_number_value"] = total_grads_by_cat["number"] + 2

    # Add together the lower estimates, and separately, the upper
    # estimates. Five values are added at once: one value for every
    # subject_area_of_degree
    totals_dict = {}
    for cat in total_grads_by_cat[var].unique():
        cat_df = total_grads_by_cat[total_grads_by_cat[var] == cat]  # Create DataFrame containing only given category, e.g. graduates who obtained first degrees
        lower_total = cat_df["lower_number_value"].sum()
        upper_total = cat_df["upper_number_value"].sum()
        totals_dict[cat] = [lower_total, upper_total]

    return_df = pd.DataFrame(totals_dict).T
    return_df = return_df.rename(
        columns = {0: "total_lower_estimate", 1: "total_upper_estimate"})
    return_df.index = return_df.index.rename(var)
    return return_df
country_totals_df = find_range(
    grads_by_country_subject,
    "country_of_provider")


def plot_range(df):

    fig = go.Figure()

    fig.add_trace(
            go.Scatter(
                name="total_lower_estimate",
                mode="markers", x = df.index,
                y = df["total_lower_estimate"],
                marker_size=10,
                marker_color=px.colors.qualitative.Plotly[7],
                marker_symbol="diamond"))
    fig.add_trace(
            go.Scatter(name="total_lower_estimate",
                mode="markers",
                x = df.index,
                y = df["total_upper_estimate"],
                marker_size=20,
                marker_color=px.colors.qualitative.Plotly[8],
                marker_symbol = "line-ew-open"))

    fig.update_layout(
            yaxis = dict(
                title="number",
                showline=True,
                linewidth=1,
                linecolor="black",
                zerolinecolor="black",
                mirror=True,
                gridcolor="black"),
            xaxis = dict(
                title = df.index.name,
                showline=True,
                linewidth=1,
                linecolor="black",
                zerolinecolor="black",
                mirror=True,
                gridcolor="black"),
            plot_bgcolor="white",
            legend=dict(
                title="estimate",
                borderwidth=1),
            width=900,
            height=500)
    fig.update_layout(
        title=dict(
            text=number_info,
            yref="container",
            y=0.01,
            xref="container",
            xanchor="left",
            x=0.1,
            font=dict(size=14)),
        margin=dict(b=100))

    return fig

country_count_range = plot_range(country_totals_df)

pio.write_json(
        fig=country_count_range,
        file="../data_visualisations/country_count_range",
        pretty=True,
        remove_uids=True)

# ### `provider_type`

grads_by_provider_subject = total_grads_df.query(
    'country_of_provider == "All" '
    '& provider_type != "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" & skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')
grads_by_provider_subject = grads_by_provider_subject.drop(
    columns="work_population_marker")
# grads_by_provider_subject

grads_provider_subject_fig = grouped_bar_fig(
    grads_by_provider_subject,
    "provider_type")
pio.write_json(
        fig=grads_provider_subject_fig,
        file="../data_visualisations/grads_provider_subject_fig",
        pretty=True,
        remove_uids=True)

# #### Estimating the total number of graduates by `provider_type`

# Estimates of the total number of graduates for each `provider_type`
# can be derived using knowledge of the rounding methodology that was
# used by HESA.

totals_df = find_range(grads_by_provider_subject, "provider_type")

provider_count_range = plot_range(totals_df)
pio.write_json(
        fig=provider_count_range,
        file="../data_visualisations/provider_count_range",
        pretty=True,
        remove_uids=True)

# ### `level_of_qualification_obtained`

grads_by_qualification_subject = total_grads_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained != "All" '
    '& level_of_qualification_obtained != "All postgraduate" '
    '& level_of_qualification_obtained != "All undergraduate" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity" ')
grads_by_qualification_subject = grads_by_qualification_subject.drop(
    columns="work_population_marker")
#grads_by_qualification_subject.head()

grads_qualification_subject_fig = grouped_bar_fig(
    grads_by_qualification_subject,
    "level_of_qualification_obtained")
pio.write_json(
        fig=grads_qualification_subject_fig,
        file="../data_visualisations/grads_qualification_subject_fig",
        pretty=True,
        remove_uids=True)

# #### Estimating the total number of graduates by
# `level_of_qualification_obtained`

# Estimates of the total number of graduates for each
# `level_of_qualification_obtained` can be derived using knowledge
# of the rounding methodology that was used by HESA.

totals_df = find_range(
    grads_by_qualification_subject,
    "level_of_qualification_obtained")

qualification_count_range = plot_range(totals_df)
pio.write_json(
        fig=qualification_count_range,
        file="../data_visualisations/qualification_count_range",
        pretty=True,
        remove_uids=True)

# ### `mode_of_former_study`

grads_by_mode_subject = total_grads_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')
grads_by_mode_subject = grads_by_mode_subject.drop(
    columns="work_population_marker")
#grads_by_mode_subject.head()

grads_mode_subject_fig = grouped_bar_fig(
    grads_by_mode_subject,
    "mode_of_former_study")
pio.write_json(
        fig=grads_mode_subject_fig,
        file="../data_visualisations/grads_mode_subject_fig",
        pretty=True,
        remove_uids=True)

# #### Estimating the total number of graduates by `mode_of_former_study`

# Estimates of the total number of graduates for each `mode_of_former_study`
# can be derived using knowledge of the rounding methodology that was used by
# HESA.

totals_df = find_range(grads_by_mode_subject, "mode_of_former_study")

mode_count_range = plot_range(totals_df)
pio.write_json(
        fig=mode_count_range,
        file="../data_visualisations/mode_count_range",
        pretty=True,
        remove_uids=True)

# ### `skill group`

grads_by_skill_subject = total_grads_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group != "All" & salary_band == "Total" '
    '& work_population_marker == "Paid employment is an activity"')
grads_by_skill_subject = grads_by_skill_subject.drop(
    columns="work_population_marker")
# grads_by_skill_subject

grads_skill_subject_fig = (
    grouped_bar_fig(grads_by_skill_subject, "skill_group"))
pio.write_json(
        fig=grads_skill_subject_fig,
        file="../data_visualisations/grads_skill_subject_fig",
        pretty=True,
        remove_uids=True)

medium_skilled_df = grads_by_skill_subject[
    grads_by_skill_subject["skill_group"] == "Medium skilled"]
medium_skilled_eng = medium_skilled_df[
    medium_skilled_df["subject_area_of_degree"] == "Engineering and technology"]
medium_skilled_other = medium_skilled_df[
    (medium_skilled_df["subject_area_of_degree"] == "Computing")
    | (medium_skilled_df["subject_area_of_degree"] == "Physical sciences")
    | (medium_skilled_df["subject_area_of_degree"] == "Mathematical sciences")
    | (medium_skilled_df["subject_area_of_degree"]
       == "Architecture, building and planning")]

#print(f"Engineering and technology: {medium_skilled_eng["number"].iloc[0]} "
#      f"(value has been rounded to the nearest multiple of 5)")

#print(f"Remaining four subject areas: {medium_skilled_other["number"].sum()} "
#      f"(estimate, sum calculated from rounded values)")

# #### Estimating the total number of graduates by `skill_group`

# Estimates of the total number of graduates for each `skill_group`
# can be derived using knowledge of the rounding methodology that
# was used by HESA.

totals_df = find_range(grads_by_skill_subject, "skill_group")

skill_count_range = plot_range(totals_df)
pio.write_json(
        fig=skill_count_range,
        file="../data_visualisations/skill_count_range",
        pretty=True,
        remove_uids=True)

# ## Outcome variable: `salary_band`

# ### Stacked bar plot

# Copy of total_grads_df is made with only work_population_marker s
# election changed, to avoid continuing to select only 'Paid employment
# is an activity' in future queries
total_minus_work_df = total_grads_df.copy()
total_minus_work_df = total_minus_work_df.query(
    'work_population_marker == "Paid employment is an activity"')
total_minus_work_df = total_minus_work_df.drop(
    columns="work_population_marker")

salary_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
# salary_df.head()

salary_stacked_fig = go.Figure()

for subject_area in subject_area_order:
    subset_df = salary_df[salary_df["subject_area_of_degree"]
                          == subject_area]

    salary_stacked_fig.add_trace(
        go.Bar(
            name=subject_area,
            x=subset_df["salary_band"],
            y=subset_df["number"],
            marker_color = subject_palette_plotly.get(subject_area)))

salary_stacked_fig.update_layout(
    yaxis = dict(
        title = "number",
        showline=True,
        linewidth=1,
        linecolor="black",
        zerolinecolor="black",
        mirror=True,
        gridcolor="black"),
    xaxis = dict(
        title = "salary_band",
        showline=True,
        linewidth=1,
        linecolor="black",
        zerolinecolor="black",
        mirror=True,
        gridcolor="black"),
    plot_bgcolor="white",
    legend = dict(title = "subject_area_of_degree", borderwidth=1),
    bargroupgap=0.2,
    barmode="stack",
    width=900,
    height=500)

salary_stacked_fig.update_traces(
    marker=dict(
        line=dict(
            width=1, color="black")))

salary_stacked_fig.update_layout(
    title=dict(
        text=number_stacked_info,
        yref="container",
        y=0.05,
        xref="container",
        xanchor="left",
        x=0.08,
        font=dict(size=14)),
    margin=dict(b=140))

pio.write_json(
        fig=salary_stacked_fig,
        file="../data_visualisations/salary_stacked_fig",
        pretty=True,
        remove_uids=True)

# The stacked bar plot above shows the `salary_band` distribution for
# all graduates included in this analysis.

# #### Estimating total count/ `number` in stacked bar plot

# Estimating total count (i.e. 'number') for each salary band using
# knowledge of rounding methodology used by HESA
def find_salary_range(df):
    total_grads = df.copy()
    # Up to 2 was either subtracted from, or added to, each raw value
    # to reach the nearest multiple of 5
    # Create columns to have the estimated lowest and highest number
    # of people at each salary band
    total_grads["lower_number_value"] = total_grads["number"] - 2
    total_grads["upper_number_value"] = total_grads["number"] + 2

    # Add together the lower estimates, and separately, the upper
    # estimates. Do so separately for each salary band (i.e. add
    # subjects areas up).
    totals_dict = {}
    for salary_band in df["salary_band"].unique():
        lower_total = total_grads[total_grads["salary_band"]
                                  == salary_band]["lower_number_value"].sum()
        upper_total = total_grads[total_grads["salary_band"]
                                  == salary_band]["upper_number_value"].sum()
        totals_dict[salary_band] = [lower_total, upper_total]

    return_df = pd.DataFrame(totals_dict).T
    return_df = return_df.rename(
        columns = {0: "total_lower_estimate", 1: "total_upper_estimate"})
    return_df.index = return_df.index.rename("salary_band")
    return return_df  # Returns DataFrame with upper and lower salary band estimates

salary_range_df = find_salary_range(salary_df)
# salary_range_df.head()

salary_range_fig = go.Figure()

salary_range_fig.add_trace(
    go.Scatter(
        name="lower_estimate",
        x=salary_range_df.index,
        y=salary_range_df["total_lower_estimate"],
        mode="markers",
        marker_symbol="line-ew",
        marker_size=25,
        marker_color="red"))

salary_range_fig.add_trace(
    go.Bar(
        name="upper_estimate",
        x=salary_range_df.index,
        y=salary_range_df["total_upper_estimate"],
        marker_color="yellow",
        opacity=0.5))

salary_range_fig.update_layout(
    yaxis = dict(
        title = "number",
        showline=True,
        linewidth=1,
        linecolor="black",
        mirror=True,
        gridcolor="black",
        zerolinecolor="black"),
    xaxis = dict(
        title = "salary_band",
        showline=True,
        linewidth=1,
        linecolor="black",
        mirror=True,
        gridcolor="black",
        zerolinecolor="black"),
    plot_bgcolor="white",
    legend = dict(title = "subject_area_of_degree", borderwidth=1),
    width=900, height=500)

salary_range_fig.update_traces(
    marker=dict(
        line=dict(
            width=2,
            color="red",
            dash="dot")),
    selector=({"name": "lower_estimate"}))

salary_range_fig.update_traces(
    marker = dict(
        line = dict(
            width = 1,
            color = "black")),
    selector=({"name": "upper_estimate"}))

pio.write_json(
        fig=salary_range_fig,
        file="../data_visualisations/salary_range_fig",
        pretty=True,
        remove_uids=True)

# The figure above shows the range within which estimated values for
# `number` lie (prior to rounding). The bars show the
# upper estimate, while the dotted lines show the lower estimate.

# ## Explanatory variables' relationship with `salary_band`

# ### `subject_area_of_degree` and `salary_band`

subject_salary_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
#subject_salary_df.head()

# #### Bar charts

subject_facet_fig = make_subplots(5, 1, shared_xaxes=True)
i = 1
for subject_area in subject_area_order:
    subset_df = subject_salary_df[subject_salary_df["subject_area_of_degree"]
                                  == subject_area]
    subject_facet_fig.add_trace(
        go.Bar(
            name=subject_area,
            x=subset_df["salary_band"],
            y=subset_df["percent"],
            marker_color=subject_palette_plotly.get(subject_area)),
        row=i,
        col=1)
    i += 1

subject_facet_fig.update_xaxes(
    title = "salary_band",
    showline=True,
    linewidth=1,
    linecolor="black",
    zerolinecolor="black",
    mirror=True,
    gridcolor="black")

subject_facet_fig.update_yaxes(
    title = "percent",
    showline=True,
    linewidth=1,
    linecolor="black",
    zerolinecolor="black",
    mirror=True,
    gridcolor="black")

subject_facet_fig.update_layout(
    plot_bgcolor="white",
    legend = dict(title="subject_area_of_degree", borderwidth=1),
    bargroupgap=0.1,
    width=900,
    height=800)

subject_facet_fig.update_traces(
    marker = dict(
        line = dict(
            width = 1,
            color = "black")))

subject_facet_fig.update_layout(
    title=dict(
        text=number_info,
        yref="container",
        y=0.05,
        xref="container",
        xanchor="left",
        x=0.08,
        font=dict(size=14)),
    margin=dict(b=160))

pio.write_json(
        fig=subject_facet_fig,
        file="../data_visualisations/subject_facet_fig",
        pretty=True,
        remove_uids=True)

# ### `country_of_provider` and `salary_band`

country_salary_df = total_minus_work_df.query(
    'country_of_provider != "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
# country_salary_df.head()

# #### Facet bar plots

# Function to sort categories in logical order for some plots
def sort_column_values(df, column):
    if column == "skill_group":
        # Using the skill_group column's data type encoded as a pandas
        # categorical data type causes undesired behaviour
        # with this plot
        df["skill_group"] = df["skill_group"].astype("str")
        df = df.sort_values(
                by=column,
                key=lambda x: x.replace({
                        "High skilled": 0,
                        "Medium skilled": 1,
                        "Low skilled": 2}))

    elif column == "level_of_qualification_obtained":
        df = df.sort_values(
                by=column,
                key=lambda x: x.replace({
                        "First degree": 0,
                        "Other undergraduate": 1,
                        "Postgraduate (taught)": 2,
                        "Postgraduate (research)": 3}))

    elif column == "provider_type":
        # Below, the provider_type column's values are sorted in order
        # to display the HEP plot first on the facet plot. Not all
        # subjects area categories are present in FECs, so displaying
        # the FEC plot first causes undesired behaviour with the plot's
        # colours/ legend
        df = df.sort_values(
                by=column,
                key=lambda x: x.replace({
                        "Higher education providers (HEPs)": 0,
                        "Further education colleges (FECs)": 1}))

    return df

# Function to plot facet bar plots
def facet_bar(df, column):
    df = sort_column_values(df, column)

    fig = make_subplots(
            rows=df[column].nunique(),
            cols=1,
            subplot_titles=df[column].unique().tolist(), shared_xaxes=True)

    visibility=True

    for subject_area in df["subject_area_of_degree"].unique():
        i = 1  # Row counter
        p = 0  # Palette item counter
        for category in df[column].unique():  # Create a plot of values in every category
            subset_df = df[(df[column] == category)
                           & (df["subject_area_of_degree"] == subject_area)]
            fig.add_trace(
                go.Bar(
                    name = subject_area,
                    x=subset_df["salary_band"],
                    y=subset_df["percent"],
                    visible=visibility,
                    legendgroup=subject_area,
                    marker_color=category_palette[p]),
                row=i,
                col=1)
            i += 1
            p += 1
        visibility=False  # Only make first subject area visible

    # Settings to use with buttons to show and hide subject area traces
    # to the plot depending upon subject area selected
    visibility_lists = {}
    number_of_cats = df[column].nunique()
    number_of_subjects = df["subject_area_of_degree"].nunique()
    total_length = number_of_cats * number_of_subjects

    i = 0

    for subject_area in df["subject_area_of_degree"].unique():
        visibility_list = []
        visibility_list.extend((number_of_cats * i) * [False])
        visibility_list.extend(number_of_cats * [True])
        difference = total_length - len(visibility_list)
        visibility_list.extend(difference * [False])
        i += 1
        visibility_lists[subject_area] = visibility_list

    # Settings to use with buttons to change annotations depending upon
    # subject area selected
    fig.update_layout(
            plot_bgcolor="white",
            title=dict(
                text=percent_info,
                yref="container",
                y=0.05,
                xref="container",
                xanchor="left",
                x=0.3,
                font=dict(size=14)),
            margin=dict(b=160),
            legend=dict(title = "subject_area_of_degree", borderwidth=1),
            showlegend=False,
            bargroupgap=0.1,
            height=700,
            width=900)

    phys_annotation = go.layout.Annotation(
        dict(
            xref="paper",
            yref="paper",
            x=-0.01,
            y=1.13,
            showarrow=False,
            text="Physical sciences",
            name="title annotation",
            visible=True,
            font=dict(size=24)))

    math_annotation = go.layout.Annotation(
        dict(
            xref="paper",
            yref="paper",
            x=-0.01,
            y=1.13,
            showarrow=False,
            text="Mathematical sciences",
            name="title annotation",
            visible=True,
            font=dict(size=24)))

    eng_annotation = go.layout.Annotation(
        dict(
            xref="paper",
            yref="paper",
            x=-0.01,
            y=1.13,
            showarrow=False,
            text="Engineering and technology",
            name="title annotation",
            visible=True,
            font=dict(size=24)))

    comp_annotation = go.layout.Annotation(
        dict(
            xref="paper",
            yref="paper",
            x=-0.01,
            y=1.13,
            showarrow=False,
            text="Computing",
            name="title annotation",
            visible=True,
            font=dict(size=24)))

    arch_annotation = go.layout.Annotation(
        dict(
            xref="paper",
            yref="paper",
            x=-0.01,
            y=1.13,
            showarrow=False,
            text="Architecture, building and planning",
            name="title annotation",
            visible=True,
            font=dict(size=24)))

    plot_title_annotations = [
        phys_annotation,
        math_annotation,
        eng_annotation,
        comp_annotation,
        arch_annotation]

    # Putting all current plot annotations in a list (fig.layout.annotations is a tuple)
    plot_annotations= [x for x in fig.layout.annotations]

    # Main title annotation is added to figure (states default subject area, e.g. # "Physical sciences")
    fig.add_annotation(phys_annotation)

    n_categories = df[column].nunique()
    subplot_titles=plot_annotations[0: n_categories]

    annotation_dict ={}
    for subject_area in subject_area_order:
        annotation_list = subplot_titles.copy()  # Annotation_list should contain subplot title annotations, as well as main title (subject area) annotation
        to_append = [x for x in plot_title_annotations if x.text == subject_area]
        annotation_list.append(to_append[0])
        annotation_dict[subject_area] = annotation_list

    fig.update_layout(
            updatemenus=[
                dict(
                    type="buttons",
                    x = -0.2,
                    direction="down",
                    showactive=True,
                    buttons=list([
                        dict(
                            label="Physical sciences",
                            method="update",
                            args=[{"visible": visibility_lists["Physical sciences"]},
                                  {"annotations": annotation_dict["Physical sciences"]}]),
                        dict(
                            label="Mathematical sciences",
                             method="update",
                             args=[{"visible": visibility_lists["Mathematical sciences"]},
                                   {"annotations": annotation_dict["Mathematical sciences"]}]),
                        dict(
                            label="Engineering and technology",
                             method="update",
                             args=[{"visible": visibility_lists["Engineering and technology"]},
                                   {"annotations": annotation_dict["Engineering and technology"]}]),
                        dict(
                            label="Computing",
                             method="update",
                             args=[{"visible": visibility_lists["Computing"]},
                                  {"annotations": annotation_dict["Computing"]}]),
                        dict(
                            label="Architecture, building & planning",
                             method="update",
                             args=[{"visible": visibility_lists["Architecture, building and planning"]},
                                   {"annotations": annotation_dict["Architecture, building and planning"]}])
                    ]))])

    fig.update_xaxes(
            title = "salary_band",
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black",
            categoryorder="array",
            categoryarray=salary_band_order)

    fig.update_yaxes(
            title = "percent",
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black")

    fig.update_traces(marker = dict(line = dict(width = 1, color = "black")))

    return fig

country_facet_fig = facet_bar(country_salary_df, "country_of_provider")
pio.write_json(
        fig=country_facet_fig,
        file="../data_visualisations/country_facet_fig",
        pretty=True,
        remove_uids=True)

# #### Stacked bar plots

def stacked_bar_subjects(df, column, input_palette):
    df = sort_column_values(df, column)
    total_rows = df[column].nunique()  # Create one subplot for every category
    fig = make_subplots(
            total_rows,
            1,
            shared_xaxes=True,
            subplot_titles=list(df[column].unique()))

    i = 1
    showlegend=True

    for subject_area in subject_area_order:
        legend_group= f"{subject_area} group"  # Legend items grouped in order to control subject area display on all subplots with one legend entry

        for category in df[column].unique():
            subset_df = df[(df["subject_area_of_degree"] == subject_area)
                           & (df[column] == category)]

            fig.add_trace(go.Bar(name=subject_area,
                                 x=subset_df["salary_band"],
                                 y=subset_df["number"],
                                 marker_color = input_palette.get(subject_area),
                                 showlegend=showlegend,
                                 legendgroup=legend_group),
                          i, 1)

            i += 1

            showlegend=False  # Set to False (and again to True below) in order to only print one legend entry per subject

        i = 1
        showlegend=True

    fig.update_xaxes(
            title = "salary_band",
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black",
            categoryorder="array",
            categoryarray=salary_band_order)

    fig.update_yaxes(
            title = "number",
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black")

    fig.update_layout(
            plot_bgcolor="white",
            legend = dict(
                title = "subject_area_of_degree",
                borderwidth=1),
            bargroupgap=0.2,
            barmode="stack",
            width=900,
            height=800)

    fig.update_traces(marker = dict(line = dict(width = 1, color = "black")))

    fig.update_layout(
            title=dict(
                text=number_stacked_info,
                yref="container",
                y=0.05,
                xref="container",
                xanchor="left",
                x=0.05,
                font=dict(size=14)),
            margin=dict(b=170))

    return fig

stacked_country_fig = stacked_bar_subjects(
    country_salary_df,
    "country_of_provider",
    subject_palette_plotly)
pio.write_json(
        fig=stacked_country_fig,
        file="../data_visualisations/stacked_country_fig",
        pretty=True,
        remove_uids=True)

# The `number` values for each coloured bar shown above have been
# rounded to the nearest multiple of 5, therefore stacking 5 bars
# compounds inaccuracies due to rounding. Also note the difference in
# scales for the `number` value for
# each category (i.e. country).

# Estimating total count/ 'number' value for each salary band using
# knowledge of rounding methodology that was used by HESA.
def find_salary_categorical_range(df, var):  # var = explanatory variable
    total_grads_by_cat = df.copy()
    # Up to 2 was either subtracted from, or added to, each raw value
    # to reach the nearest multiple of 5
    total_grads_by_cat["lower_number_value"] = total_grads_by_cat["number"] - 2
    total_grads_by_cat["lower_number_value"] \
        = (total_grads_by_cat["lower_number_value"]
           .where(total_grads_by_cat["lower_number_value"] >= 0, 0))  # Replace negative numbers with 0, as negative values are invalid
    total_grads_by_cat["upper_number_value"] = total_grads_by_cat["number"] + 2

    # Add together the lower estimates, and separately, the upper
    # estimates. Do so separately for each salary band, and for
    # each category
    totals_dict = {}

    for cat in total_grads_by_cat[var].unique():
        # Create DataFrame including only a single category of
        # explanatory variable
        cat_df = total_grads_by_cat[total_grads_by_cat[var] == cat]
        salary_totals_dict = {}  # Total for given category
        for salary_band in cat_df["salary_band"].unique():
            selected_band_df = cat_df[cat_df["salary_band"] == salary_band]
            lower_total = selected_band_df["lower_number_value"].sum()
            upper_total = selected_band_df["upper_number_value"].sum()
            salary_totals_dict[salary_band] = [lower_total, upper_total]
        totals_dict[cat] = salary_totals_dict

    df_list = []
    for dict_title, dict in totals_dict.items():
        return_df = pd.DataFrame(dict).T
        return_df = return_df.rename(
            columns = {0: "total_lower_estimate", 1: "total_upper_estimate"})
        return_df["salary_band"] = return_df.index
        return_df[var] = dict_title  # Add a new column with name of category to DataFrame
        df_list.append(return_df)

    final_df = pd.concat(df_list)

    return final_df

country_range_df = find_salary_categorical_range(
    country_salary_df,
    "country_of_provider")
# country_range_df.head()

def salary_categorical_range_fig(
        df,
        column,
        input_palette):
    df = sort_column_values(df, column)

    total_rows = df[column].nunique()  # Create one subplot for every category
    fig = make_subplots(
            total_rows,
            1,
            shared_xaxes=True,
            subplot_titles=list(df[column].unique()))

    i = 1  # Row counter
    p = 0  # Palette item counter
    for category in df[column].unique():
        subset_df = df[df[column] == category]
        legendgroup = f"{category} plot"

        fig.add_trace(
                go.Bar(
                    name="upper estimate",
                    x=subset_df["salary_band"],
                    y=subset_df["total_upper_estimate"],
                    opacity=0.5,
                    marker_color = input_palette[p],
                    legendgroup=legendgroup),
                i,
            1)

        fig.add_trace(
                go.Scatter(
                    name="lower estimate",
                    x=subset_df["salary_band"],
                    y=subset_df["total_lower_estimate"],
                    mode="markers",
                    legendgroup=legendgroup,
                    marker_symbol="line-ew",
                    marker_size=20),
                i,
                1)

        i += 1
        p += 1

    fig.update_traces(
            marker = dict(
                line = dict(width = 2, color = "red", dash="dot")),
            selector=({"name": "lower estimate"}))

    fig.update_traces(
            marker = dict(line = dict(width = 1, color = "black")),
            selector=({"name": "upper estimate"}))

    fig.update_xaxes(
            title = "salary_band",
            showline=True,
            linewidth=1,
            linecolor="black",
            mirror=True,
            gridcolor="black",
            zerolinecolor="black",
            categoryorder="array",
            categoryarray=salary_band_order)

    fig.update_yaxes(
            title = "number",
            showline=True,
            linewidth=1,
            linecolor="black",
            zerolinecolor="black",
            mirror=True,
            gridcolor="black")


    fig.update_layout(
            plot_bgcolor="white",
            legend = dict(
                title = "subject_area_of_degree",
                borderwidth=1),
            bargroupgap=0.2,
            width=900,
            height=800)

    return fig

country_range_fig = salary_categorical_range_fig(
    country_range_df,
    "country_of_provider",
    category_palette)
pio.write_json(
        fig=country_range_fig,
        file="../data_visualisations/country_range_fig",
        pretty=True,
        remove_uids=True)

### `provider_type` and `salary_band`

provider_salary_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type != "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
#provider_salary_df

# #### Facet bar plots

provider_facet_fig = facet_bar(provider_salary_df, "provider_type")
pio.write_json(
        fig=provider_facet_fig,
        file="../data_visualisations/provider_facet_fig",
        pretty=True,
        remove_uids=True)

phys_fec_df = provider_salary_df.query(
    'provider_type == "Further education colleges (FECs)" '
    'and subject_area_of_degree == "Physical sciences"')
# print(phys_fec_df[phys_fec_df["number"] > 0])

math_fec_df = provider_salary_df.query(
    'provider_type == "Further education colleges (FECs)" '
    'and subject_area_of_degree == "Mathematical sciences"')
# print(math_fec_df[math_fec_df["number"] > 0])

# #### Stacked bar plot

stacked_provider_fig = stacked_bar_subjects(
    provider_salary_df,
    "provider_type",
    subject_palette_plotly)
stacked_provider_fig.update_layout(width=800, height=600)
pio.write_json(
        fig=stacked_provider_fig,
        file="../data_visualisations/stacked_provider_fig",
        pretty=True,
        remove_uids=True)

provider_range_df = find_salary_categorical_range(
    provider_salary_df,
    "provider_type")
provider_range_fig = salary_categorical_range_fig(
    provider_range_df,
    "provider_type", category_palette)
provider_range_fig.update_layout(height=500)
pio.write_json(
        fig=provider_range_fig,
        file="../data_visualisations/provider_range_fig",
        pretty=True,
        remove_uids=True)

# ### `level_of_qualification_obtained` and `salary_band`

qualification_salary_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained != "All" '
    '& level_of_qualification_obtained != "All undergraduate" '
    '& level_of_qualification_obtained != "All postgraduate" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
# qualification_salary_df.head()

# #### Facet bar plots

qualification_facet_fig = facet_bar(
    qualification_salary_df,
    "level_of_qualification_obtained")
pio.write_json(
        fig=qualification_facet_fig,
        file="../data_visualisations/qualification_facet_fig",
        pretty=True,
        remove_uids=True)

math_other_undergraduate = qualification_salary_df.query(
    'subject_area_of_degree == "Mathematical sciences" '
    '& country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained != "All" '
    '& level_of_qualification_obtained == "Other undergraduate" '
    '& mode_of_former_study == "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
# math_other_undergraduate

# #### Stacked bar plots

stacked_qualification_fig = stacked_bar_subjects(
    qualification_salary_df,
    "level_of_qualification_obtained",
    subject_palette_plotly)
pio.write_json(
        fig=stacked_qualification_fig,
        file="../data_visualisations/stacked_qualification_fig",
        pretty=True,
        remove_uids=True)

qualification_range_df = find_salary_categorical_range(
    qualification_salary_df,
    "level_of_qualification_obtained")
qualification_range_fig = salary_categorical_range_fig(
    qualification_range_df,
    "level_of_qualification_obtained",
    category_palette)
pio.write_json(
        fig=qualification_range_fig,
        file="../data_visualisations/qualification_range_fig",
        pretty=True,
        remove_uids=True)

# ### `mode_of_former_study` and `salary_band`

mode_salary_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')
#mode_salary_df.head()

# #### Facet bar plots

mode_facet_fig = facet_bar(mode_salary_df, "mode_of_former_study")
mode_facet_fig.update_layout(height=600)
pio.write_json(
        fig=mode_facet_fig,
        file="../data_visualisations/mode_facet_fig",
        pretty=True,
        remove_uids=True)

# #### Stacked bar plots

stacked_mode_fig = stacked_bar_subjects(
    mode_salary_df,
    "mode_of_former_study",
    subject_palette_plotly)
stacked_mode_fig.update_layout(height=500)
pio.write_json(
        fig=stacked_mode_fig,
        file="../data_visualisations/stacked_mode_fig",
        pretty=True,
        remove_uids=True)

mode_range_df = find_salary_categorical_range(
    mode_salary_df,
    "mode_of_former_study")
mode_range_fig = salary_categorical_range_fig(
    mode_range_df,
    "mode_of_former_study",
    category_palette)
mode_range_fig.update_layout(height=500)
pio.write_json(
        fig=mode_range_fig,
        file="../data_visualisations/mode_range_fig",
        pretty=True,
        remove_uids=True)

# ##### Investigating the relationship between `mode_of_study` and
# `level_of_qualification_obtained`

mode_qualification_frequency = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained != "All" '
    '& level_of_qualification_obtained != "All undergraduate" '
    '& level_of_qualification_obtained != "All postgraduate" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band == "Total"')

mode_qualification_frequency \
    = mode_qualification_frequency.drop(
        columns=[
            "country_of_provider",
            "provider_type",
            "skill_group",
            "salary_band",
            "percent"])
# mode_qualification_frequency.head()

mode_qualification_figs = px.bar(
    mode_qualification_frequency,
    x="level_of_qualification_obtained",
    y="number",
    color="mode_of_former_study",
    color_discrete_map = {
        "Full-time": px.colors.qualitative.Plotly[8],
        "Part-time": px.colors.qualitative.Plotly[9]},
    facet_col="subject_area_of_degree",
    facet_col_wrap=3,
    facet_col_spacing=0.1,
    facet_row_spacing=0.1)

mode_qualification_figs.update_xaxes(
    showline=True,
    linewidth=1,
    linecolor="black",
    mirror=True,
    gridcolor="black")

mode_qualification_figs.update_yaxes(
    showline=True,
    linewidth=1,
    linecolor="black",
    mirror=True,
    gridcolor="black")

mode_qualification_figs.for_each_annotation(
    lambda x: x.update(text=x.text.split("=")[-1]))

mode_qualification_figs.update_layout(
    barmode="group",
    plot_bgcolor="white",
    legend = dict(title = "subject_area_of_degree", borderwidth=1),
    showlegend=True,
    bargap=0.1,
    bargroupgap=0.1,
    height=600,
    width=850)

mode_qualification_figs.update_traces(
    marker = dict(line = dict(width = 1, color = "black")))

mode_qualification_figs.update_layout(
    title=dict(
        text=number_info,
        yref="container",
        y=0.005,
        xref="container",
        xanchor="left",
        x=0.04,
        font=dict(size=14)),
    margin=dict(b=170))

pio.write_json(
        fig=mode_qualification_figs,
        file="../data_visualisations/mode_qualification_figs",
        pretty=True,
        remove_uids=True)

# The DataFrame subsets below contain further detail which is not shown
# clearly using the above plots.

# mode_qualification_frequency[
#     (mode_qualification_frequency["subject_area_of_degree"]
#      == "Physical sciences")
#     | (mode_qualification_frequency["subject_area_of_degree"]
#        == "Mathematical sciences")]

# mode_qualification_frequency[
#     (mode_qualification_frequency["subject_area_of_degree"]
#      == "Architecture, building and planning")
#     & (mode_qualification_frequency["level_of_qualification_obtained"]
#        == "Postgraduate (research)")]


# Below, a series of plots show the `salary_band` distribution
# differences between part-time and full-time `mode_of_study`, across
# different categories for  `level_of_qualification_obtained`.
first_degree_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "First degree" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')

other_undergraduate_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "Other undergraduate" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')

postgraduate_taught_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "Postgraduate (taught)" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')

postgraduate_research_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "Postgraduate (research)" '
    '& mode_of_former_study != "All" '
    '& skill_group == "All" '
    '& salary_band != "Total"')

mode_first_fig = stacked_bar_subjects(
    first_degree_df,
    "mode_of_former_study",
    subject_palette_plotly)
mode_first_fig.update_layout(height=500)
pio.write_json(
        fig=mode_first_fig,
        file="../data_visualisations/mode_first_fig",
        pretty=True,
        remove_uids=True)

mode_other_fig = stacked_bar_subjects(
    other_undergraduate_df,
    "mode_of_former_study",
    subject_palette_plotly)
mode_other_fig.update_layout(height=500)
pio.write_json(
        fig=mode_other_fig,
        file="../data_visualisations/mode_other_fig",
        pretty=True,
        remove_uids=True)

mode_pgt_fig = stacked_bar_subjects(
    postgraduate_taught_df,
    "mode_of_former_study",
    subject_palette_plotly)
mode_pgt_fig.update_layout(height=500)
pio.write_json(
        fig=mode_pgt_fig,
        file="../data_visualisations/mode_pgt_fig",
        pretty=True,
        remove_uids=True)

mode_pgr_fig = stacked_bar_subjects(
    postgraduate_research_df,
    "mode_of_former_study",
    subject_palette_plotly)
mode_pgr_fig.update_layout(height=500)
pio.write_json(
        fig=mode_pgr_fig,
        file="../data_visualisations/mode_pgr_fig",
        pretty=True,
        remove_uids=True)

# ### `skill_group` and `salary_band`

skill_salary_df = total_minus_work_df.query(
    'country_of_provider == "All" '
    '& provider_type == "All" '
    '& level_of_qualification_obtained == "All" '
    '& mode_of_former_study == "All" '
    '& skill_group != "All" '
    '& salary_band != "Total"')
#provider_salary_df.head()

# #### Facet bar plots

skill_facet_fig = facet_bar(skill_salary_df, "skill_group")
pio.write_json(
        fig=skill_facet_fig,
        file="../data_visualisations/skill_facet_fig",
        pretty=True,
        remove_uids=True)

# #### Stacked bar plots

stacked_skill_fig = stacked_bar_subjects(
    skill_salary_df,
    "skill_group",
    subject_palette_plotly)
stacked_skill_fig.update_layout(height=650)
pio.write_json(
        fig=stacked_skill_fig,
        file="../data_visualisations/stacked_skill_fig",
        pretty=True,
        remove_uids=True)

skill_range_df = find_salary_categorical_range(
    skill_salary_df,
    "skill_group")
skill_range_fig = salary_categorical_range_fig(
    skill_range_df,
    "skill_group",
    category_palette)
skill_range_fig.update_layout(height=650)
pio.write_json(
        fig=skill_range_fig,
        file="../data_visualisations/skill_range_fig",
        pretty=True,
        remove_uids=True)