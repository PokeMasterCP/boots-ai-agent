import os


def resolve_in_working_dir(working_dir, path):
    boundary = os.path.abspath(working_dir)
    resolved = os.path.abspath(os.path.join(boundary, path))
    # The separator matters: a bare startswith would also accept a sibling
    # directory such as calculator_backup.
    if resolved != boundary and not resolved.startswith(boundary + os.sep):
        return None, boundary
    return resolved, None
