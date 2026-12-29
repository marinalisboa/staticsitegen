import os
import shutil
from textnode import TextType, TextNode
from block_markdown import markdown_to_html_node

def delete_public_dir_safety_check(destination_directory: str) -> None:
    this_file = os.path.abspath(__file__)
    this_dir = os.path.dirname(this_file)
    if os.path.basename(this_dir) != "src":
        raise ValueError(f"Unexpected location of main.py: {this_dir}; Expecting 'src/main.py'. Refusing to delete {destination_directory}")
    project_root = os.path.dirname(this_dir)
    project_root_name = os.path.basename(project_root)

    abs_destin_dir = os.path.abspath(destination_directory)
    destination_project_root = os.path.dirname(abs_destin_dir) 
    if os.path.basename(destination_project_root) != project_root_name or os.path.basename(abs_destin_dir) != "public":
        raise ValueError(f"Refusing to delete unexpected path: {abs_destin_dir}")

def copy_directory_content(source_directory: str, destination_directory: str) -> None:
    if not os.path.exists(source_directory):
        raise ValueError("source directory path does not exist")
    if not os.path.isdir(source_directory):
        raise ValueError("the source path must be a directory")

    if os.path.exists(destination_directory):
        if not os.path.isdir(destination_directory):
            raise ValueError("the destination path must be a directory")
        delete_public_dir_safety_check(destination_directory)
        print(f"Deleting directory tree {destination_directory}")
        shutil.rmtree(destination_directory)
    print(f"Making directory {destination_directory}")
    os.mkdir(destination_directory)
    recursive_copy_directory_content(source_directory, destination_directory)

def recursive_copy_directory_content(source_path: str, destination_path: str) -> None:
    source_content_list = os.listdir(source_path)
    for item in source_content_list:
        item_path = os.path.join(source_path, item)
        if os.path.isfile(item_path):
            print(f"Copying file {item_path}")
            shutil.copy(item_path, destination_path)
        if os.path.isdir(item_path):
            dir_path = os.path.join(destination_path, item)
            print(f"Making directory {dir_path}")
            os.mkdir(dir_path)
            recursive_copy_directory_content(item_path, dir_path)

def extract_title(markdown : str) -> str:
    stripped_markdown = markdown.strip()
    first_line = stripped_markdown.split("\n", maxsplit=1)[0]
    stripped_first_line = first_line.strip()
    if stripped_first_line.startswith("# "):
        return stripped_first_line.split("# ", maxsplit=1)[1]
    else:
        raise ValueError("markdown file should start with an h1 header")

def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, encoding="utf-8") as f:
        md_contents = f.read()
    with open(template_path, encoding="utf-8") as f:
        template = f.read()
    html_node = markdown_to_html_node(md_contents)
    html_string = html_node.to_html()
    title = extract_title(md_contents)
    template_with_title = template.replace("{{ Title }}", title)
    full_html = template_with_title.replace("{{ Content }}", html_string)
    os.makedirs(os.path.dirname(dest_path), exist_ok=True)
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(full_html)


def main():
    print(TextNode("This is some anchor text", TextType.LINK, "https://www.boot.dev"))
    copy_directory_content("./static", "./public")
    generate_page("content/index.md", "template.html", "public/index.html")


main()
