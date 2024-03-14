import re
import os

# Define the input and output file paths
input_file_path = '/Users/ltrestka/Desktop/src/poms_src/poms.wiki/experimenters_corner/Experimenters-Corner.md'  # Adjust to your input file
output_file_path = '/Users/ltrestka/Desktop/src/poms_src/poms.wiki/experimenters_corner/Experimenters-Corner.md'  # Adjust to your output file

# Compile the regex pattern for matching and capturing the necessary parts of the URL
pattern = re.compile(r'\(https://github\.com/fermitools/poms/wiki/(?!images/)([^\)]+)\)')

def replace_url(match):
    # Split the URL path on slashes and replace underscores with dashes
    parts = match.group(1).split('/')
    new_path = '-'.join(part.replace('_', '-') for part in parts)
    # Construct the new URL
    return f'(https://github.com/fermitools/poms/wiki/{new_path})'

# Open the input file for reading and the output file for writing
with open(input_file_path, 'r') as input_file, open(output_file_path, 'w') as output_file:
    for line in input_file:
        # Replace matching URLs in the line
        new_line = pattern.sub(replace_url, line)
        # Write the modified line to the output file
        output_file.write(new_line)

print(f'Processed {input_file_path} and saved changes to {output_file_path}.')
