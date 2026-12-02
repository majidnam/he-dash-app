# he-dash-app

This is a Dash application project which displays the results of an exploratory data analysis (EDA) of graduate salary data. The graduates included in the analysis had obtained higher education qualifications in certain STEM fields from UK education providers. 

The EDA was originally conducted in a separate repository, `he-data-eda`. However, the contents of `he-data-eda`, including EDA steps and analysis insights, may not all have been presented in this current repository (`he-dash-app`), and may have been changed in this repository.

## Data Attribution and Licence
This project uses data from the Higher Education Statistics Agency, HESA (www.hesa.ac.uk), under a [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). The licence's deed is at https://creativecommons.org/licenses/by/4.0/ and legal code at https://creativecommons.org/licenses/by/4.0/legalcode.

The title of the data set used in this project is:
 *  'UK permanent address graduates in full-time paid employment in the UK by subject area of degree, salary band, country of provider, provider type, level of qualification obtained, mode of former study, skill group, work population marker and academic year'

The data was obtained from HESA's website via the following webpage:
https://www.hesa.ac.uk/data-and-analysis/graduates/table-30,
by clicking the 'Download source data (zip)' link on the page. This link's URL is: 
https://www.hesa.ac.uk/data-and-analysis/graduates/table-30.zip.

I have made modifications and applied transformations to this data throughout this project, as shown and/ or described within the files in this repository. Many of these transformations are shown in the `graph_creation.py` file, such as the transformations applied to create the Plotly data visualisations, which are then used inside the Dash application. 

## Data Visualisations
The `make_visualisations.py` file in this project's `make_visualisation` folder shows the transformations applied to the data from HESA to create the Plotly data visualisations, which were then converted, and written to files in this project's `data_visualisations` folder. 

Most of the work in `make_visualisations.py` had originally been completed in a .ipynb file in a separate repository, `he-data-eda`. However, as this repository's `make_visualisations.py` file is mainly used for the creation of data visualisations, it does not contain some of the content in the other repository. For example, it does not show all the EDA that was conducted in the other repository, and does not include most written EDA insights. In addition, the contents in the other repository which have been used in `make_visualisations.py` may have been changed.

## Acknowledgements
This project uses various open-source tools developed by others, the most notable of which are listed below. Special thanks are due to the developers and maintainers of these tools.

* [Dash](https://plotly.com/dash/)
* [Plotly](https://plotly.com/python/)
* [Python](https://www.python.org) and [the Python standard library](https://docs.python.org/3/library/index.html)
* CSS
* [pandas](https://pandas.pydata.org/)
* [Jupyter Notebooks](https://jupyter.org/)

## Licences
* This project uses data from HESA under CC BY 4.0; see the 'Data Attribution and Licence' section above for data attribution and licence information.
* The source code and analysis in this project is licensed under the terms of the BSD 3-Clause licence; see this project's LICENSE.md file for licence information. 
