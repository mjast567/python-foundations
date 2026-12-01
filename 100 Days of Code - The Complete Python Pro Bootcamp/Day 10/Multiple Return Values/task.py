def format_name(f_name, l_name):
    """Take a first and last name and return a title case version of that"""
    formated_f_name = f_name.title()
    formated_l_name = l_name.title()
    return f"{formated_f_name} {formated_l_name}"


print(format_name("AnGEla", "YU"))
