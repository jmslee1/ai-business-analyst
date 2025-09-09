def save_to_file(data, filename):
    """Saves the provided data to a specified file."""
    with open(filename, 'w') as file:
        file.write(data)