import os
import shutil
from block_utils import markdown_to_html_node, extract_title

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    for item in os.listdir(dir_path_content):
        path = os.path.join(dir_path_content, item)
        if os.path.isfile(path):
            if not item.endswith('.md'): continue
            name_without_ext = item[:-3]
            generate_page(path, template_path, os.path.join(dest_dir_path, name_without_ext + '.html'))

        else:
            generate_pages_recursive(path, template_path, os.path.join(dest_dir_path, item))


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")

    md = None
    with open(from_path, 'r') as f:
        md = f.read()

    template = None
    with open(template_path, 'r') as f:
        template = f.read()

    title = extract_title(md)
    html = markdown_to_html_node(md).to_html()

    content = template.replace("{{ Title }}", title)
    content = content.replace("{{ Content }}", html)

    os.makedirs(os.path.join(*dest_path.split("/")[:-1]), exist_ok=True)
    with open(dest_path, 'w') as f:
        f.write(content)


def mirror_dir_contents(src_dir, target_dir):
    if os.path.exists(target_dir):
        shutil.rmtree(target_dir)

    os.mkdir(target_dir)

    for item in os.listdir(src_dir):
        path = os.path.join(src_dir, item)
        if os.path.isfile(path):
            shutil.copy(path, target_dir)

        else:
            mirror_dir_contents(path, os.path.join(target_dir, item))



def main():
     mirror_dir_contents('static', 'public')
     generate_pages_recursive('content', 'template.html', 'public')

if __name__ == "__main__":
    main()
