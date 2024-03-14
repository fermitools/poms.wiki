import os

def rename_index_markdown(root_dir):
    # Walk through each directory in the root directory
    for dirpath, dirnames, filenames in os.walk(root_dir):
        for dirname in dirnames:
            if dirnames == '.git':
                continue
            # Construct the full path to the directory
            full_dir_path = os.path.join(dirpath, dirname)
            # Construct the expected full path to the index.markdown file
            index_file_path = os.path.join(full_dir_path, 'index.markdown')
            
            # Check if index.markdown exists in this directory
            if os.path.exists(index_file_path):
                # Generate the new filename based on the directory name
                new_filename = dirname.replace('_', '-').title().replace('-', ' ')
                # Replace spaces with dashes for the final new filename
                new_filename = new_filename.replace(' ', '-') + '.md'
                new_file_path = os.path.join(full_dir_path, new_filename)
                
                # Rename the file
                os.rename(index_file_path, new_file_path)
                print(f"Renamed '{index_file_path}' to '{new_file_path}'")

if __name__ == '__main__':
    root_dir = '/Users/ltrestka/Desktop/src/poms_src/poms.wiki'  # Replace with the path to your directory
    rename_index_markdown(root_dir)
