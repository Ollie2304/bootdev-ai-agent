import os


def get_files_info(working_directory, directory="."):
    path = os.path.join(working_directory, directory)
    abs_target = os.path.abspath(path)

    if not abs_target.startswith(os.path.abspath(working_directory)):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(abs_target):
        return f'Error: "{directory}" is not a directory'

    dir_list = []
    try:
        for item in os.listdir(abs_target):
            abs_target_item = os.path.join(abs_target, item)
            dir_list.append(
                f"- {item}: file_size={os.path.getsize(abs_target_item)} bytes, is_dir={os.path.isdir(abs_target_item)}"
            )
        return "\n".join(dir_list)
    except Exception as e:
        return f"Error: {e}"
