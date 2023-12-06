import inspect
from CompNeuroPy.analysis_functions import (
    my_raster_plot,
    get_nanmean,
    get_nanstd,
    get_population_power_spectrum,
    get_power_spektrum_from_time_array,
    get_pop_rate,
    plot_recordings,
    get_number_of_zero_decimals,
    get_number_of_decimals,
    sample_data_with_timestep,
    time_data_add_nan,
    rmse,
    rsse,
    get_minimum,
    get_maximum,
)


def func_doc_to_md(func):
    """
    Generate Markdown documentation for a Python function.

    Parameters:
        func: callable
            The Python function for which documentation is to be generated.

    Returns:
        markdown_doc: str
            Markdown documentation for the given function.
    """
    # Get the function name
    function_name = func.__name__

    # Get the docstring of the function
    docstring = func.__doc__

    # Get information about the function parameters and return values
    signature = inspect.signature(func)
    parameters = signature.parameters

    # Generate Markdown documentation
    # Add function name as header
    md_lines = [f"## {function_name}\n"]

    # Add description from docstring
    # The description is all of docstring up to the occurrence of the string "Parameters:" or "Args:" or "Returns:" (whichever comes first)
    description_str = None
    if docstring:
        description_lines = []
        doc_lines: list[str] = docstring.split("\n")
        for line in doc_lines:
            if "Parameters:" in line or "Args:" in line or "Returns:" in line:
                break
            else:
                # Remove leading whitespace
                line = line.strip()
                # Add line to description_lines
                description_lines.append(f"{line}")
        # Combine the lines of the description into a single string
        description_str = "\n".join(description_lines)
        # Remove leading and trailing line breaks
        description_str = description_str.strip()
        # Again split the description into lines and add md line breaks
        description_lines = description_str.split("\n")
        for description_lines_line_idx, description_lines_line in enumerate(
            description_lines
        ):
            description_lines[
                description_lines_line_idx
            ] = f"{description_lines_line}<br>"
        description_str = "\n".join(description_lines)

    # Add description_str if available
    if description_str:
        md_lines.append(f"{description_str}\n")

    # Add parameters section
    md_lines.append("### Parameters\n")
    for param_name, param in parameters.items():
        # Add parameter name
        param_name_line = f"- **{param_name}**:"
        # search for line for param in docstring
        if docstring:
            doc_lines: list[str] = docstring.split("\n")
            for line_idx, line in enumerate(doc_lines):
                if f"{param_name}:" in line:
                    # if "parameter name:" is found, add the rest of the line to the parameter name line
                    param_name_line += f" {line.split(f'{param_name}:')[1].strip()}"
                    break
        # Add parameter name line
        md_lines.append(f"{param_name_line}<br>")
        # everything in docstring after the line containing "parameter name:" and before the next line containing "parameter name:" is the description of the parameter
        param_description_str = None
        if docstring:
            param_description_lines = []
            doc_lines: list[str] = docstring.split("\n")
            for line in doc_lines[line_idx + 1 :]:
                # if "Parameters:" or "Args:" or "Returns:" or any parameter name + ":" from parameters.keys() is found, stop adding lines to the parameter description
                if (
                    "Parameters:" in line
                    or "Args:" in line
                    or "Returns:" in line
                    or any(
                        [param_name + ":" in line for param_name in parameters.keys()]
                    )
                ):
                    break
                else:
                    # Remove leading whitespace
                    line = line.strip()
                    # Add line to param_description_lines
                    param_description_lines.append(f"{line}")
            # Combine the lines of the description into a single string
            param_description_str = "\n".join(param_description_lines)
            # Remove leading and trailing line breaks
            param_description_str = param_description_str.strip()
            # Again split the description into lines and add 4 spaces and md line breaks
            param_description_lines = []
            for line in param_description_str.split("\n"):
                param_description_lines.append(f"    {line}<br>")
            param_description_str = "\n".join(param_description_lines)
        # Add parameter description if available
        if param_description_str:
            md_lines.append(f"{param_description_str}\n")
        else:
            md_lines.append("\n")

    # If "Returns:" is found in docstring, add the Retruns section
    if docstring and "Returns:" in docstring:
        # Add returns section
        md_lines.append("### Returns\n")
        # search for lines containing colon in docstring after the line containing "Returns:"
        # these lines are the return values
        # the lines after each return value are the return value descriptions of this return value
        doc_lines: list[str] = docstring.split("\n")
        # get the line idx of the line containing "Returns:"
        for line_idx, line in enumerate(doc_lines):
            if "Returns:" in line:
                break
        returns_line_idx = line_idx
        # iterate over the lines after the line containing "Returns:"
        for line_idx, line in enumerate(doc_lines[returns_line_idx + 1 :]):
            # if line contains colon, it is a return value -> add it to the markdown documentation
            if ":" in line:
                # get the return value name
                return_value_name = line.split(":")[0].strip()
                # get the return value type hint
                return_value_description = line.split(":")[1].strip()
                # add both to the markdown documentation
                md_lines.append(
                    f"- **{return_value_name}**: {return_value_description}<br>"
                )
                # now look for the return value description
                # the description is all of docstring after the line containing the return value name and before the next line containing a colon
                return_value_description_str = None
                return_value_description_lines = []
                for line_idx2, line2 in enumerate(
                    doc_lines[returns_line_idx + 1 + line_idx + 1 :]
                ):
                    if ":" in line2:
                        break
                    else:
                        # Remove leading whitespace
                        line2 = line2.strip()
                        # Add line to return_value_description_lines
                        return_value_description_lines.append(f"{line2}")
                # Combine the lines of the description into a single string
                return_value_description_str = "\n".join(return_value_description_lines)
                # Remove leading and trailing line breaks
                return_value_description_str = return_value_description_str.strip()
                # Again split the description into lines and add 4 spaces and md line breaks
                return_value_description_lines = []
                for line in return_value_description_str.split("\n"):
                    return_value_description_lines.append(f"    {line}<br>")
                return_value_description_str = "\n".join(return_value_description_lines)
                # Add return value description if available
                if return_value_description_str:
                    md_lines.append(f"{return_value_description_str}\n")
                else:
                    md_lines.append("\n")
                # set line_idx to line_idx+line_idx2
                line_idx = line_idx + line_idx2

    return "\n".join(md_lines)


def func_list_to_md_list(func_list: list):
    """
    Generate Markdown documentation for a list of Python functions.

    Parameters:
        func_list: list of callable
            The Python functions for which documentation is to be generated.

    Returns:
        markdown_doc_list: list of str
            List of Markdown documentation for the given functions.
    """
    markdown_doc_list = []
    for func in func_list:
        if func_list.index(func) == 0:
            ### add first horizontal line
            markdown_doc_list.append("---\n")
        # get markdown documentation for func
        markdown_doc = func_doc_to_md(func)
        # add a horizontal line to separate the markdown documentation of different functions
        markdown_doc += "\n---\n"
        # add markdown documentation to markdown_doc_list
        markdown_doc_list.append(markdown_doc)
    return markdown_doc_list


def func_list_to_md_file(md_file_name, func_list, title="", description=""):
    """
    Generate Markdown documentation for a list of Python functions and save it to a file.

    Parameters:
        func_list: list of callable
            The Python functions for which documentation is to be generated.
        md_file_name: str
            The name of the Markdown file to which the documentation is to be saved.
        title: str, optional, default=""
            The title of the Markdown file.
        description: str, optional, default=""
            A general description of the Markdown file.
    """
    # get markdown documentation list for func_list
    markdown_doc_list = func_list_to_md_list(func_list)

    # create a string containing a header containing title, a general description and table of contents
    # split description into lines and remove leading and trailing whitespace
    description_lines = [line.strip() for line in description.split("\n")]
    # combine the lines of the description into a single string, add markdown line breaks
    description = "\n<br>".join(description_lines)
    # add title and description to header
    md_header = f"# {title}\n\n{description}\n## Table of Contents\n\n"
    for func in func_list:
        # get the function name
        function_name = func.__name__
        # add a link to the function documentation
        md_header += f"- [{function_name}](#{function_name})\n"
    # add line break
    md_header += "\n"

    # combine the header and the markdown documentation of the functions
    markdown_doc = md_header + "\n".join(markdown_doc_list)

    # save the markdown documentation to the file
    with open(md_file_name, "w") as f:
        f.write(markdown_doc)


if __name__ == "__main__":
    func_list_to_md_file(
        md_file_name="Analysis-functions.md",
        func_list=[
            my_raster_plot,
            get_nanmean,
            get_nanstd,
            get_population_power_spectrum,
            get_power_spektrum_from_time_array,
            get_pop_rate,
            plot_recordings,
            get_number_of_zero_decimals,
            get_number_of_decimals,
            sample_data_with_timestep,
            time_data_add_nan,
            rmse,
            rsse,
            get_minimum,
            get_maximum,
        ],
        title="Analysis Functions",
        description="""This file contains the documentation for the functions defined in analysis_functions.py
        All functions can be imported from CompNeuroPy
        E.g.:
        from CompNeuroPy import my_raster_plot
        """,
    )
