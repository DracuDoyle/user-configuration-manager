def add_setting( settings_dict, setting ):

    key, value = setting
    key = key.lower()
    value = value.lower()

    if key in settings_dict.keys():
        return f"Setting '{ key }' already exists! Cannot add a new setting with this name."
    else:
        settings_dict[ key ] = value
        return f"Setting '{ key }' added with value '{ value }' successfully!"


def update_setting( settings_dict, setting ):

    key, value = setting
    key = key.lower()
    value = value.lower()

    if key in settings_dict.keys():
        settings_dict[ key ] = value
        return f"Setting '{ key }' updated to '{ value }' successfully!"
    else:
        return f"Setting '{ key }' does not exist! Cannot update a non-existing setting."


def delete_setting( settings_dict, key ):

    key = key.lower()

    if key in settings_dict.keys():
        del settings_dict[ key ]
        return f"Setting '{ key }' deleted successfully!"
    else:
        return "Setting not found!"


def view_settings( settings_dict ):
    
    if not settings_dict:
        return 'No settings available.'
    
    show_settings = 'Current User Settings:\n'

    for key, value in settings_dict.items():
        
        key = key.capitalize()

        show_settings += f'{ key }: { value }\n'
    
    return show_settings



# example

test_settings = {
    'Theme': 'dark',
    'Notifications': 'enabled',
    'Volume': 'high'
}

print( view_settings( test_settings ) )

# testing...

print( add_setting( { 'theme': 'light' }, ( 'THEME', 'dark' ) ) )
print( add_setting( { 'theme': 'light' }, ( 'volume', 'high' ) ) )

print( update_setting( { 'theme': 'light'}, ( 'theme', 'dark' ) ) )
print( update_setting( { 'theme': 'light'}, ( 'volume', 'high' ) ) )
